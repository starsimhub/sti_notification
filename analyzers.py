"""
Local analyzers for the Zimbabwe sti_notification calibration.

SyphTransmissionEvents
    Tracks syphilis transmission events (source, destination, source stage,
    network attribution) via a monkey-patch on ``syph.set_prognoses``.
    Aggregates online into per-source counts (for Lorenz / superspreader
    analysis) and a (src_cat, dst_cat, stage) matrix (for the transmission
    matrix). Memory-bounded: a few hundred KB per sim regardless of
    transmission volume.

    Categories: F_fsw, F_other, M_client, M_other. Source stage one of
    primary, secondary, early_latent, late_latent, unknown.

    The matrix is restricted to ``events_window`` (default 2010-2025) to
    focus on the calibration plateau; per-source counts span the full sim.
"""

from collections import defaultdict
import numpy as np
import sciris as sc
import starsim as ss


class SyphTransmissionEvents(ss.Analyzer):
    """Aggregate syph transmission counts for Lorenz + transmission matrix.

    Args:
        events_window: (year_start, year_end) for the transmission matrix
            aggregation. Per-source counts always cover the full sim.
        name: analyzer name (default 'syph_transmission_events')
    """

    def __init__(self, events_window=(2010, 2025), name='syph_transmission_events',
                 *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = name
        self.events_window = events_window
        self.src_count = defaultdict(int)
        self.matrix = defaultdict(int)
        self.by_year = defaultdict(lambda: defaultdict(int))
        return

    def init_post(self):
        super().init_post()
        sim = self.sim
        # The model may not have syph (e.g. discharging-only runs); be defensive
        if not hasattr(sim.diseases, 'syph'):
            return
        syph = sim.diseases.syph
        nw = sim.networks.structuredsexual
        ppl = sim.people
        original = syph.set_prognoses
        src_count = self.src_count
        matrix = self.matrix
        by_year = self.by_year
        events_lo, events_hi = self.events_window

        def categorize(uid):
            if ppl.female[uid]:
                return 'F_fsw' if nw.fsw[uid] else 'F_other'
            return 'M_client' if nw.client[uid] else 'M_other'

        def stage_of(uid):
            if syph.primary[uid]: return 'primary'
            if syph.secondary[uid]: return 'secondary'
            if syph.early[uid]: return 'early_latent'
            if syph.late[uid]: return 'late_latent'
            return 'unknown'

        def instrumented(uids, source_uids=None, ti=None):
            if source_uids is not None and len(source_uids) > 0:
                cti = ti if ti is not None else syph.ti
                try:
                    year = int(syph.t.timevec[cti].year)
                except Exception:
                    year = -1
                src_arr = np.atleast_1d(source_uids)
                dst_arr = np.atleast_1d(uids)
                in_window = events_lo <= year < events_hi
                for s, d in zip(src_arr, dst_arr):
                    src_count[int(s)] += 1
                    if in_window:
                        key = (categorize(s), categorize(d), stage_of(s))
                        matrix[key] += 1
                        by_year[year][key] += 1
            return original(uids, source_uids, ti)

        syph.set_prognoses = instrumented
        return

    def step(self):
        # All work happens in the monkey-patched set_prognoses.
        return

    def as_dict(self):
        """Serializable snapshot for outputs."""
        return {
            'src_count': dict(self.src_count),
            'matrix': {f'{k[0]}|{k[1]}|{k[2]}': v
                       for k, v in self.matrix.items()},
            'by_year': {str(y): {f'{k[0]}|{k[1]}|{k[2]}': v
                                  for k, v in d.items()}
                        for y, d in self.by_year.items()},
            'events_window': list(self.events_window),
        }


class CareTimingAnalyzer(ss.Analyzer):
    """Per-episode "treated within N months of acquisition" metric, for
    one or more windows simultaneously (3mo + 6mo, etc.).

    Stricter than ``tx_success / new_inf`` (which counts ALL successful
    treatments and ALL new infections in window — re-infections inflate
    both num and denom, and treatments of pre-window infections inflate
    only the numerator). This metric is per-episode:

      ``{d}_inf_treated_within_{N}mo`` = "agent was newly infected at
      time T then successfully treated within N months of T".

    For each disease tracks a per-agent ``ti_last_inf`` (overwritten on
    every new infection event for that agent), then on each step
    inspects every linked treatment's ``outcomes[disease].successful``
    uids; for each successful uid checks whether
    ``(ti - ti_last_inf) <= window_steps_N`` for each window N. If yes,
    increments the corresponding result. A cure at 4 months counts for
    the 6mo result but not the 3mo result.

    Args:
        disease_names: list of disease names to track.
        treatment_disease_map: dict mapping treatment intervention name
            to disease name.
        windows_months: list of cure-timing windows in months
            (default [3, 6]).
        name: analyzer name (default 'care_timing').

    Reads:
        sim.diseases[d].new_infected() per step.
        sim.interventions[tx].outcomes[d].successful per step.

    Writes (per disease, per window):
        results[f'{d}_inf_treated_within_{N}mo'], indexed by the
        timestep on which the CURE happened. Sum over window for the
        numerator; pair with sim.results[d].new_infections for the
        denominator.

    Backwards-compat: accepts ``window_months=`` (singular) as well;
    converted to a one-element list internally.
    """
    def __init__(self, disease_names, treatment_disease_map,
                 windows_months=None, window_months=None,
                 name='care_timing', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = name
        self.disease_names = list(disease_names)
        self.treatment_disease_map = dict(treatment_disease_map)
        if windows_months is None and window_months is not None:
            windows_months = [int(window_months)]
        if windows_months is None:
            windows_months = [3, 6]
        self.windows_months = [int(w) for w in windows_months]
        states = [ss.FloatArr(f'{d}_ti_last_inf', default=np.nan)
                  for d in self.disease_names]
        self.define_states(*states)

    def init_results(self):
        super().init_results()
        results = sc.autolist()
        for d in self.disease_names:
            for w in self.windows_months:
                results += [
                    ss.Result(f'{d}_inf_treated_within_{w}mo', dtype=int, kind='flow',
                              label=(f'{d} infections treated within '
                                     f'{w}mo of acquisition'),
                              auto_plot=False),
                ]
        self.define_results(*results)

    def step(self):
        sim = self.sim
        ti = self.ti
        dt_year = sim.t.dt_year if sim.t.dt_year else 1/12
        window_steps = {w: max(1, int(round(w / 12.0 / dt_year)))
                        for w in self.windows_months}

        # 1. Update ti_last_inf for agents newly infected this step.
        for d in self.disease_names:
            disease = sim.diseases.get(d)
            if disease is None:
                continue
            ti_arr = getattr(self, f'{d}_ti_last_inf')
            new_inf = disease.new_infected().uids  # Analyzers run after the diseases' step, so this step's infections
            if len(new_inf):
                ti_arr[new_inf] = ti

        # 2. For each tracked treatment, check window membership.
        for tx_name, d in self.treatment_disease_map.items():
            tx = sim.interventions.get(tx_name)
            if tx is None:
                continue
            outcomes = getattr(tx, 'outcomes', None)
            if outcomes is None:
                continue
            disease_out = outcomes.get(d) if hasattr(outcomes, 'get') else None
            if disease_out is None:
                continue
            succ = disease_out.get('successful') if hasattr(disease_out, 'get') \
                   else getattr(disease_out, 'successful', None)
            if succ is None or len(succ) == 0:
                continue
            ti_arr = getattr(self, f'{d}_ti_last_inf')
            last_inf = ti_arr[succ]
            valid = ~np.isnan(last_inf)
            gap = ti - last_inf
            for w, n_steps in window_steps.items():
                in_window = valid & (gap <= n_steps)
                n_in = int(in_window.sum())
                if n_in:
                    self.results[f'{d}_inf_treated_within_{w}mo'][ti] += n_in
        return


class VDSEtiology(ss.Analyzer):
    """VDS etiology diagnostic (heavy-ish; for diagnostic runs, not full sweeps).

    Each step, among adult women in ``age_range`` who are symptomatic for any
    of NG/CT/TV/BV (i.e. presenting with vaginal discharge), records:
      - the denominator (n women) and the VDS count (n with discharge);
      - per-pathogen carriage among VDS women (``.infected``) -> the etiology
        marginals, which sum to >1 under coinfection;
      - the 15 mutually-exclusive infection combinations among VDS women,
        which sum to the VDS count.

    Counts are unscaled (proportions are ratios, so population scale cancels).
    Pool over a window post-hoc for stable proportions (see diagnostics driver).
    """

    MARGINALS = ('ng', 'ct', 'tv', 'bv')
    COMBOS = ('ng_only', 'ct_only', 'tv_only', 'bv_only',
              'ng_ct', 'ng_tv', 'ng_bv', 'ct_tv', 'ct_bv', 'tv_bv',
              'ng_ct_tv', 'ng_ct_bv', 'ng_tv_bv', 'ct_tv_bv',
              'ng_ct_tv_bv')

    def __init__(self, age_range=(15, 49), name='vds_etiology', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = name
        self.age_range = age_range
        return

    def init_results(self):
        super().init_results()
        defs = [ss.Result('n_women', dtype=int, scale=False, label='Adult women'),
                ss.Result('n_vds', dtype=int, kind='stock', scale=False, label='Women with vaginal discharge')]
        defs += [ss.Result(f'marg_{p}', dtype=int, kind='stock', scale=False, label=f'VDS with {p.upper()}')
                 for p in self.MARGINALS]
        defs += [ss.Result(c, dtype=int, kind='stock', scale=False, label=c) for c in self.COMBOS]
        self.define_results(*defs)
        return

    def step(self):
        sim = self.sim
        ti = self.ti
        ppl = sim.people
        dis = sim.diseases
        lo, hi = self.age_range
        womenf = (ppl.age >= lo) & (ppl.age <= hi) & ppl.female

        inf = {p: getattr(dis, p).infected for p in self.MARGINALS}
        symp = {p: getattr(dis, p).symptomatic for p in self.MARGINALS}
        vds = womenf & (symp['ng'] | symp['ct'] | symp['tv'] | symp['bv'])

        self.results['n_women'][ti] = len(womenf.uids)
        self.results['n_vds'][ti] = len(vds.uids)
        for p in self.MARGINALS:
            self.results[f'marg_{p}'][ti] = len((vds & inf[p]).uids)

        ng, ct, tv, bv = (inf['ng'], inf['ct'], inf['tv'], inf['bv'])
        combo = {
            'ng_only': ng & ~ct & ~tv & ~bv, 'ct_only': ~ng & ct & ~tv & ~bv,
            'tv_only': ~ng & ~ct & tv & ~bv, 'bv_only': ~ng & ~ct & ~tv & bv,
            'ng_ct': ng & ct & ~tv & ~bv, 'ng_tv': ng & ~ct & tv & ~bv,
            'ng_bv': ng & ~ct & ~tv & bv, 'ct_tv': ~ng & ct & tv & ~bv,
            'ct_bv': ~ng & ct & ~tv & bv, 'tv_bv': ~ng & ~ct & tv & bv,
            'ng_ct_tv': ng & ct & tv & ~bv, 'ng_ct_bv': ng & ct & ~tv & bv,
            'ng_tv_bv': ng & ~ct & tv & bv, 'ct_tv_bv': ~ng & ct & tv & bv,
            'ng_ct_tv_bv': ng & ct & tv & bv,
        }
        for c, mask in combo.items():
            self.results[c][ti] = len((vds & mask).uids)
        return


class VDSPresenters(ss.Analyzer):
    """Etiology of women *presenting* with vaginal discharge (diagnostic use).

    Each step, among women in ``age_range`` who sought care for discharge in the
    step (the ``seek_care`` events of NG/CT/TV/BV), records the count, per-pathogen
    carriage (marginals, which sum to >1 under coinfection), and the 15
    mutually-exclusive combinations plus ``none`` (no NG/CT/TV/BV). A woman
    counts as carrying the infection whose ``seek_care`` event brought her, even
    if it cleared later in the same step. This is the
    population an etiology study at clinics samples, unlike ``VDSEtiology``, which
    counts every woman with symptoms whether or not she presents. Runs as an
    analyzer, at the end of the step, so it sees the step's seek_care events and
    infection status before the next step's treatment.
    """

    MARGINALS = VDSEtiology.MARGINALS
    COMBOS = VDSEtiology.COMBOS

    def __init__(self, age_range=(15, 49), name='vds_presenters', *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = name
        self.age_range = age_range
        return

    def init_results(self):
        super().init_results()
        defs = [ss.Result('n_pres', dtype=int, kind='flow', scale=False, label='Women presenting with discharge'),
                ss.Result('none', dtype=int, kind='flow', scale=False, label='Presenting with none of NG/CT/TV/BV')]
        defs += [ss.Result(f'marg_{p}', dtype=int, kind='flow', scale=False, label=f'Presenting with {p.upper()}') for p in self.MARGINALS]
        defs += [ss.Result(c, dtype=int, kind='flow', scale=False, label=c) for c in self.COMBOS]
        self.define_results(*defs)
        return

    def step(self):
        sim = self.sim
        ti = self.ti
        ppl = sim.people
        dis = sim.diseases
        lo, hi = self.age_range
        seekers = ss.uids()
        for p in self.MARGINALS:
            seekers = seekers | dis[p].seek_care.uids
        f = seekers[ppl.female[seekers] & (ppl.age[seekers] >= lo) & (ppl.age[seekers] <= hi)]
        self.results['n_pres'][ti] = len(f)
        if not len(f):
            return
        # A woman carries the infection whose symptoms brought her to care, even if it cleared later in the same step
        inf = {p: np.asarray(dis[p].infected[f], bool) | np.isin(f, dis[p].seek_care.uids) for p in self.MARGINALS}
        for p in self.MARGINALS:
            self.results[f'marg_{p}'][ti] = int(inf[p].sum())
        for c in self.COMBOS:
            parts = c.replace('_only', '').split('_')
            mask = np.ones(len(f), bool)
            for p in self.MARGINALS:
                mask &= inf[p] if p in parts else ~inf[p]
            self.results[c][ti] = int(mask.sum())
        self.results['none'][ti] = int((~np.logical_or.reduce([inf[p] for p in self.MARGINALS])).sum())
        return


class PresenterEtiology(ss.Intervention):
    """True infection status among people *presenting* for NG/CT/TV testing.

    The positive predictive value of the POC panel, and therefore the share
    of index cases whose treatment (and partner notification) is a false
    positive, depends on prevalence among the people who are tested, not on
    population prevalence. This recorder measures that denominator.

    Implemented as an Intervention (not an Analyzer) so that it can run at
    the *start* of the intervention list, before detection and treatment
    modules clear infections. Two presenter channels are recorded:

      * ``care``: symptomatic care-seekers (the ``seek_care`` events of
        NG/CT/TV/BV from the last disease step), i.e. the VDS/UDS stream.
      * ``pn``: partners who attended via PN on the previous step
        (``pn.ti_notified == ti - 1``). They are routed to testing inside
        PN's step and treated on the following step, so at this point they
        have not yet been treated.

    Results (unscaled counts, by sex f/m and channel care/pn):
    ``n_{ch}_{sex}`` presenters; ``{p}_{ch}_{sex}`` presenters infected with
    p in {ng, ct, tv}; ``ngct_{ch}_{sex}`` infected with NG or CT;
    ``any_{ch}_{sex}`` infected with any of NG/CT/TV.
    """

    PATHOGENS = ('ng', 'ct', 'tv')
    CHANNELS = ('care', 'pn')
    SEXES = ('f', 'm')

    def __init__(self, name='presenter_etiology', pn_name='pn', *args, **kwargs):
        super().__init__(name=name, *args, **kwargs)
        self.pn_name = pn_name
        return

    def init_results(self):
        super().init_results()
        defs = []
        for ch in self.CHANNELS:
            for sx in self.SEXES:
                for k in ('n',) + self.PATHOGENS + ('ngct', 'any'):
                    defs.append(ss.Result(f'{k}_{ch}_{sx}', dtype=int, kind='flow', scale=False,
                                          auto_plot=False))
        self.define_results(*defs)
        return

    def _record(self, mask, ch):
        sim = self.sim
        ti = self.ti
        dis = sim.diseases
        female = sim.people.female
        inf = {p: dis[p].infected for p in self.PATHOGENS}
        for sx, sexmask in (('f', female), ('m', ~female)):
            m = mask & sexmask
            self.results[f'n_{ch}_{sx}'][ti] = len(m.uids)
            for p in self.PATHOGENS:
                self.results[f'{p}_{ch}_{sx}'][ti] = len((m & inf[p]).uids)
            self.results[f'ngct_{ch}_{sx}'][ti] = len((m & (inf['ng'] | inf['ct'])).uids)
            self.results[f'any_{ch}_{sx}'][ti] = len(
                (m & (inf['ng'] | inf['ct'] | inf['tv'])).uids)
        return

    def step(self):
        sim = self.sim
        ti = self.ti
        dis = sim.diseases
        seekers = ss.uids()
        for p in ('ng', 'ct', 'tv', 'bv'):
            d = dis.get(p)
            if d is not None:
                seekers = seekers | d.seek_care.uids  # The care seekers that syndromic_vds/uds and the POC panel see
        self._record(sim.people.uid.isin(seekers), 'care')
        self.seekers = seekers  # Kept for CureRoutes, which classifies this step's treatments
        self.seekers_by = {p: dis[p].seek_care.uids for p in self.PATHOGENS}
        self.symptomatic_by = {p: (dis[p].symptomatic | dis[p].pid).uids for p in self.PATHOGENS}  # For CureRoutes
        self.pn_attendees = ss.uids()
        pn = sim.interventions.get(self.pn_name)
        if pn is not None and ti > 0:
            attending = pn.ti_notified == (ti - 1)
            self._record(attending, 'pn')
            self.pn_attendees = attending.uids
        return


class CureRoutes(ss.Analyzer):
    """ Successful treatments of NG, CT, and TV in women, by the route that brought the woman to treatment.

    Uses the presenters that PresenterEtiology recorded at the start of the same step, before treatment:
      * ``pn``: she attended as a notified partner
      * ``own``: she sought care for symptoms of this infection
      * ``other_discharge``: she sought care for another cause of discharge (another STI or non-STI discharge)
      * ``other``: none of these (for example, treated through expedited partner therapy)
    Results ``{route}_{p}_f``, counts per step, scaled to the population like the disease results, plus
    ``other_discharge_symp_{p}_f``, the ``other_discharge`` cures in which this infection was itself symptomatic.
    """
    ROUTES = ('pn', 'own', 'other_discharge', 'other')
    TX = {'ng': 'ng_tx', 'ct': 'ct_tx', 'tv': 'metronidazole'}

    def __init__(self, name='cure_routes', **kwargs):
        super().__init__(name=name, **kwargs)
        return

    def init_results(self):
        super().init_results()
        self.define_results(*[ss.Result(f'{r}_{p}_f', dtype=int, kind='flow', auto_plot=False)
                              for r in self.ROUTES + ('other_discharge_symp',) for p in self.TX])
        return

    def step(self):
        sim, ti = self.sim, self.ti
        pe = sim.interventions.get('presenter_etiology')
        if pe is None or not hasattr(pe, 'seekers'):
            return
        female = sim.people.female
        for p, txname in self.TX.items():
            tx = sim.interventions.get(txname)
            out = getattr(tx, 'outcomes', None) or {}
            if tx is None or p not in out:
                continue
            succ = out[p].get('successful', ss.uids()) & (tx.ti_treated == ti).uids
            succ = succ[female[succ]]
            pn = succ & pe.pn_attendees
            own = (succ - pn) & pe.seekers_by[p]
            other_dis = (succ - pn - own) & pe.seekers
            other = succ - pn - own - other_dis
            for r, u in zip(self.ROUTES, (pn, own, other_dis, other)):
                self.results[f'{r}_{p}_f'][ti] = len(u)
            self.results[f'other_discharge_symp_{p}_f'][ti] = len(other_dis & pe.symptomatic_by[p])
        return
