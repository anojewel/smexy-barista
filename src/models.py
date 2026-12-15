# 👾 imports: numpy
import numpy as np
# 👾 end imports

# 👾 solver: sexyefdy is installed with pip (see requirements.txt)
from sexyefdy.src.geometry import RectangleSpace
from sexyefdy.src.fields import InternalScalarField, BoundaryConditions, Dirichlet
from sexyefdy.src.fvm import Diffusion, TransportEquation
# 👾 end solver

# 👾 constants: SI units
WATER_VISCOSITY = 3.06e-4      # Pa s, water at 93 °C (0.3165 mPa s at 90 °C, 0.2994 at 95 °C)
ESPRESSO_DENSITY = 1000.0      # kg/m³, 1 g of espresso taken as 1 ml
PUMP_PRESSURE = 9e5            # Pa, 9 bar gauge
TRIAL_PERMEABILITY = 1e-14     # m², any value works, since Darcy is linear in k
# 👾 end constants


def uniform(s):
    """👾 Shape of a uniform bed: k̂(s) = 1 at every relative height s."""
    return np.ones_like(s)


class PortaFilter:
    def __init__(self, diameter, height=None):
        """👾 The basket.

        Args:
            diameter (float): Inner diameter, m.
            height (float, optional): Depth, m. When given, a bed taller than this is rejected.
        """
        self.diameter = diameter
        self.height = height

    @property
    def area(self):
        """👾 A = π (D/2)², m²."""
        return np.pi * (self.diameter / 2)**2


class Bean:
    def __init__(self, name, roast=None):
        """👾 A label for the coffee. A calibration holds for one bean and roast only.

        Args:
            name (str): e.g. ``"house blend"``.
            roast (str, optional): e.g. ``"medium"``.
        """
        self.name = name
        self.roast = roast


class GrindSetting:
    def __init__(self, name, number, sizes=None):
        """👾 A grinder and its dial number, with an optional grain count.

        Args:
            name (str): The grinder.
            number (float): The dial number.
            sizes (array-like, optional): Counted grain diameters, m.
        """
        self.name = name
        self.number = number
        self.sizes = None if sizes is None else np.asarray(sizes, dtype=float)

    @property
    def sauter_mean(self):
        """👾 d_32 := Σd³ / Σd², the diameter with the same volume per surface as the whole count, m.

        Returns:
            float or None: None when the grind was not counted.
        """
        if self.sizes is None:
            return None
        return np.sum(self.sizes**3) / np.sum(self.sizes**2)


class Bed:
    def __init__(self, porta_filter:PortaFilter, height, permeability, shape=None, cells=120):
        """👾 The tamped bed as one column: z = 0 at the outlet, z = height at the pump.

        The permeability is k(z) = k_0 k̂(z/H): a scale k_0 set by the grind,
        times a shape k̂ of the relative height s = z/H.

        Args:
            porta_filter (PortaFilter): The basket the bed sits in.
            height (float): Bed height H, m.
            permeability (float): The scale k_0, m².
            shape (callable, optional): k̂(s), taking and returning an array. Defaults to ``uniform``.
            cells (int): Number of cells along the column.

        Raises:
            ValueError: If the height or the permeability is not positive, or the bed doesn't fit in the basket.
        """
        # 👾 checks: a real bed, and one that fits
        if height <= 0:
            raise ValueError(f"expected a positive height, got {height}")
        if permeability <= 0:
            raise ValueError(f"expected a positive permeability, got {permeability}")
        if porta_filter.height is not None and height > porta_filter.height:
            raise ValueError(f"expected the bed to fit in the {porta_filter.height} m deep basket, got {height} m")
        # 👾 end checks

        self.porta_filter = porta_filter
        self.height = height
        self.permeability = permeability
        self.shape = uniform if shape is None else shape

        # 👾 grid: sexyefdy's cell-centred column, and k at every centre
        self.grid = RectangleSpace([0, height]).grid(cells)
        z = self.grid.centre_positions[0]
        self.k = permeability * self.shape(z / height)
        # 👾 end grid

    @classmethod
    def with_flow_rate(cls, porta_filter:PortaFilter, height, flow_rate, pressure=PUMP_PRESSURE, shape=None, cells=120):
        """👾 The bed of this height whose k_0 gives ``flow_rate`` at ``pressure``.

        Darcy is linear in k: multiplying every k by λ leaves p alone and multiplies u by λ.
        So one solve with a trial k_0 gives the scale, k_0 = k_trial Q / Q_trial.

        Returns:
            Bed: The bed with the matching k_0.
        """
        # 👾 trial: solve once with any k_0
        trial = cls(porta_filter, height, TRIAL_PERMEABILITY, shape, cells)
        trial_flow_rate = trial.solve(pressure).flow_rate
        # 👾 end trial

        # 👾 scale: Q ∝ k_0
        permeability = TRIAL_PERMEABILITY * flow_rate / trial_flow_rate
        return cls(porta_filter, height, permeability, shape, cells)
        # 👾 end scale

    def solve(self, pressure=PUMP_PRESSURE, viscosity=WATER_VISCOSITY):
        """👾 Pressure in the bed, and the Darcy velocity through it, with sexyefdy.

        d/dz (k/μ dp/dz) = 0 is diffusion with φ = p and Γ = k/μ,
        between p = 0 at the outlet and p = pressure at the pump. Then u = -J.

        Args:
            pressure (float): Pump pressure Δp, Pa gauge.
            viscosity (float): μ, Pa s.

        Returns:
            Flow: The solved bed.
        """
        # 👾 diffusion: φ = p, Γ = k/μ, Dirichlet at both walls
        p = InternalScalarField(self.grid, np.zeros(self.grid.shape))
        gamma = InternalScalarField(self.grid, (self.k / viscosity).reshape(self.grid.shape))
        bcs = BoundaryConditions(self.grid, (Dirichlet(0.0), Dirichlet(pressure)))
        diffusion = Diffusion(p, gamma)
        TransportEquation(bcs, diffusion).solve()
        # 👾 end diffusion

        # 👾 darcy: u = -J on the N+1 faces along z (negative: the water flows down)
        velocity = -diffusion.face_fluxes(bcs)
        return Flow(self, p, velocity, pressure, viscosity)
        # 👾 end darcy


class Flow:
    def __init__(self, bed:Bed, pressure, velocity, pressure_drop, viscosity):
        """👾 A solved bed.

        Args:
            bed (Bed): The bed that was solved.
            pressure (InternalScalarField): p at the cell centres, Pa gauge.
            velocity (np.ndarray): Darcy velocity u at the N+1 faces, m/s.
            pressure_drop (float): Δp across the bed, Pa.
            viscosity (float): μ, Pa s.
        """
        self.bed = bed
        self.pressure = pressure
        self.velocity = velocity
        self.pressure_drop = pressure_drop
        self.viscosity = viscosity

    @property
    def flow_rate(self):
        """👾 Q = |u| A, m³/s. Every column carries the same u, since the bed changes only with height."""
        return abs(self.velocity.mean()) * self.bed.porta_filter.area

    @property
    def effective_permeability(self):
        """👾 k_eff := μ |u| H / Δp, the uniform k that gives the same flow, m²."""
        return self.viscosity * abs(self.velocity.mean()) * self.bed.height / self.pressure_drop

    def time_to(self, mass, density=ESPRESSO_DENSITY):
        """👾 Time for ``mass`` of espresso to come out, s."""
        return mass / (density * self.flow_rate)


class Experiment:
    def __init__(self,
                 dose,
                 porta_filter:PortaFilter,
                 bean:Bean,
                 grind_setting:GrindSetting,
                 tamp_height,
                 output=None,
                 flow_time=None,
                 pressure=PUMP_PRESSURE,
                 ):
        """👾 One real shot.

        Args:
            dose (float): Dry coffee in, kg.
            porta_filter (PortaFilter): The basket.
            bean (Bean): The coffee.
            grind_setting (GrindSetting): The grind.
            tamp_height (float): Height of the tamped bed, m.
            output (float, optional): Espresso out, kg.
            flow_time (float, optional): Shot time, s.
            pressure (float): Pump pressure, Pa gauge.
        """
        self.dose = dose
        self.porta_filter = porta_filter
        self.bean = bean
        self.grind_setting = grind_setting
        self.tamp_height = tamp_height
        self.output = output
        self.flow_time = flow_time
        self.pressure = pressure

    @property
    def ratio(self):
        """👾 r = output / dose."""
        return self.output / self.dose

    @property
    def flow_rate(self):
        """👾 Q = output / (ρ t), m³/s, with the shot taken as steady from start to end."""
        return self.output / (ESPRESSO_DENSITY * self.flow_time)

    @property
    def bulk_density(self):
        """👾 ρ_b := m / (A H), kg/m³: how tightly the dose is tamped."""
        return self.dose / (self.porta_filter.area * self.tamp_height)

    def calibrate(self, shape=None, cells=120):
        """👾 The bed of this shot, with k_0 scaled so the solver gives the measured flow.

        Returns:
            Bed: The calibrated bed.

        Raises:
            ValueError: If the output or the flow time was not recorded.
        """
        # 👾 measured: calibration needs the output and the time
        if self.output is None or self.flow_time is None:
            raise ValueError(f"expected output and flow_time to calibrate, got {self.output} and {self.flow_time}")
        # 👾 end measured
        return Bed.with_flow_rate(self.porta_filter, self.tamp_height, self.flow_rate, self.pressure, shape, cells)

    # 👾 two shots of the same bean and tamp: the second, read as a recipe, scaled from this one
    def grind_ratio_to(self, other, shape=None, cells=120):
        """👾 d_other / d_self, from the two measured flows.

        Args:
            other (Experiment): A second shot of the same bean and tamp, with output and flow time.
            shape (callable, optional): k̂(s), the same for both beds. Defaults to ``uniform``.
            cells (int): Number of cells along each column.

        Returns:
            float: How much coarser (above 1) or finer (below 1) the other shot's grind is.
        """
        recipe = Recipe(other.dose, other.ratio, other.flow_time, other.pressure)
        return recipe.predict(self, shape, cells).grind_ratio


class Recipe:
    def __init__(self, dose, ratio=2.0, time=30.0, pressure=PUMP_PRESSURE):
        """👾 The shot we want.

        Args:
            dose (float): Dry coffee in, kg.
            ratio (float): Espresso out over coffee in, e.g. 2 for 1:2.
            time (float): Shot time, s.
            pressure (float): Pump pressure, Pa gauge.
        """
        self.dose = dose
        self.ratio = ratio
        self.time = time
        self.pressure = pressure

    @property
    def output(self):
        """👾 Espresso out, kg."""
        return self.ratio * self.dose

    @property
    def flow_rate(self):
        """👾 Q = r m / (ρ t), m³/s."""
        return self.output / (ESPRESSO_DENSITY * self.time)

    def predict(self, reference:Experiment, shape=None, cells=120):
        """👾 The grind for this recipe, scaled from a reference shot of the same bean and tamp.

        Same tamp, so the same bulk density sets the new height. Same bean and tamp, so
        the same C in k_0 = C d², which gives d / d_ref = sqrt(k_0 / k_0,ref).

        Args:
            reference (Experiment): A measured shot, with output and flow time.
            shape (callable, optional): k̂(s), the same for both beds. Defaults to ``uniform``.
            cells (int): Number of cells along each column.

        Returns:
            Prediction: The grind ratio, the grain size if the reference was counted, and the new bed.
        """
        # 👾 reference: k_0 of the shot we know
        reference_bed = reference.calibrate(shape, cells)
        # 👾 end reference

        # 👾 height: the same bulk density, H = m / (ρ_b A)
        height = self.dose / (reference.bulk_density * reference.porta_filter.area)
        # 👾 end height

        # 👾 bed: the k_0 that gives this recipe's flow through the new height
        bed = Bed.with_flow_rate(reference.porta_filter, height, self.flow_rate, self.pressure, shape, cells)
        # 👾 end bed

        # 👾 grind: k_0 = C d² with the same C
        grind_ratio = np.sqrt(bed.permeability / reference_bed.permeability)
        return Prediction(self, reference, bed, grind_ratio)
        # 👾 end grind


class Prediction:
    def __init__(self, recipe:Recipe, reference:Experiment, bed:Bed, grind_ratio):
        """👾 What ``Recipe.predict`` found.

        Args:
            recipe (Recipe): The shot we want.
            reference (Experiment): The shot it was scaled from.
            bed (Bed): The new bed, with the k_0 the recipe needs.
            grind_ratio (float): d / d_ref.
        """
        self.recipe = recipe
        self.reference = reference
        self.bed = bed
        self.grind_ratio = grind_ratio

    @property
    def grain_size(self):
        """👾 d = (d / d_ref) d_ref in m, when the reference grind was counted. None otherwise."""
        d_ref = self.reference.grind_setting.sauter_mean
        if d_ref is None:
            return None
        return self.grind_ratio * d_ref


# 👾 the dial: d ∝ |s - s_0|, a straight line from the zero s_0, higher numbers coarser unless inverted
class Dial:
    # 👾 two shots closer than this in d can't place the zero: a slipped second on a usual shot moves d by a
    # couple of percent (d ∝ √Q), so a gap this small could be timing noise alone
    MIN_GRIND_GAP = 0.05

    # 👾 inverted: some grinders count the other way, higher numbers finer
    def __init__(self, zero, inverted=False):
        """👾 A grinder dial where grain size grows in step with the distance from the zero.

        d = a (s - s_0) for some slope a: a > 0 when a higher number grinds coarser, a < 0 when inverted.
        Every formula here uses a ratio of two distances from s_0, so the sign of a cancels from them
        and only the checks of which side of s_0 a setting is on depend on it.

        Args:
            zero (float): s_0, the setting where the line reaches d = 0 (the burrs touch).
            inverted (bool): True if a higher number grinds finer.
        """
        self.zero = zero
        self.inverted = inverted

    # 👾 +1 if a higher number grinds coarser, -1 if inverted: the sign of the slope a
    @property
    def sign(self):
        return -1 if self.inverted else 1

    @classmethod
    # 👾 inverted, as in __init__
    def from_two_shots(cls, setting, other_setting, grind_ratio, inverted=False):
        """👾 The zero from two shots of the same bean at two settings.

        (s_b - s_0) / (s_a - s_0) = d_b / d_a =: g, so s_0 = (g s_a - s_b) / (g - 1).

        Args:
            setting (float): s_a, the first shot's setting.
            other_setting (float): s_b, the second shot's setting.
            grind_ratio (float): g = d_b / d_a, from ``Experiment.grind_ratio_to``.
            inverted (bool): True if a higher number grinds finer.

        Returns:
            Dial: The dial whose line passes through both shots.

        Raises:
            ValueError: If the shots can't place the zero, with the reason in plain words.
        """
        # 👾 checks: the same setting, too close to tell apart, or the coarser number flowing slower
        if setting == other_setting:
            raise ValueError("both shots used the same setting, so they can't show how the dial scales.")
        if abs(grind_ratio - 1) < cls.MIN_GRIND_GAP:
            raise ValueError("the two shots flowed too alike to tell the settings apart. "
                             "Pull the second shot a few steps further from the first.")
        # 👾 the coarser setting is the higher number, or the lower one on an inverted dial
        sign = -1 if inverted else 1
        if sign * (other_setting - setting) * (grind_ratio - 1) < 0:
            raise ValueError(f"the shot at the {'lower' if inverted else 'higher'} number flowed as if it were "
                             f"ground finer. One of them may have channelled, or a weight or time is off. "
                             f"If your grinder counts the other way, switch the toggle under your grinder setting.")
        # 👾 end checks
        return cls((grind_ratio * setting - other_setting) / (grind_ratio - 1), inverted)

    def setting_for(self, setting, grind_ratio):
        """👾 The setting for a grind ``grind_ratio`` times the one at ``setting``: s = s_0 + (d / d_ref)(s_ref - s_0).

        Raises:
            ValueError: If ``setting`` is not on the coarse side of the zero.
        """
        # 👾 the coarse side of the zero: above it, or below it on an inverted dial
        if self.sign * (setting - self.zero) <= 0:
            side, numbers = ("below", "lower") if self.inverted else ("above", "higher")
            raise ValueError(f"your test setting has to be {side} where the burrs touch ({self.zero:g}), "
                             f"since {numbers} numbers grind coarser.")
        return self.zero + grind_ratio * (setting - self.zero)
