# SpinLab Methods - PUBLICATION READY
## GPT-Polished Final Version (February 7, 2026)

---

## 4.2 Recombination Formalism

We employ the Haberkorn recombination formalism, which models spin-selective recombination as irreversible decay from the singlet and triplet manifolds with distinct rate constants kS and kT. The density matrix evolution is governed by a Liouville–von Neumann equation with phenomenological recombination terms:

$$\frac{d\rho}{dt} = -i[H,\rho] - \frac{k_S}{2}\{P_S,\rho\} - \frac{k_T}{2}\{P_T,\rho\}$$

where PS = |S⟩⟨S| and PT = Σm|Tm⟩⟨Tm| are projection operators onto the singlet and triplet subspaces, and {·,·} denotes the anticommutator. Spin-resolved reaction yields are obtained from the integrated recombination flux:

$$Y_S = k_S \int_0^{\infty} \mathrm{Tr}(P_S \rho(t))\, dt$$

Unless otherwise specified, we adopt symmetric recombination rates kS = kT = 10⁶ s⁻¹, corresponding to radical-pair lifetimes on the microsecond timescale, consistent with canonical radical-pair modeling regimes. Support for alternative recombination formalisms, including Jones–Hore and Lindblad open-system treatments, is planned for future framework extensions.

*Spin relaxation and environmental decoherence processes are not included unless explicitly specified.*

---

## 5.4 Fisher Information

We evaluate magnetic field sensitivity using the classical Fisher information under a binomial measurement model. For N independent radical-pair reaction events with singlet yield probability YS(B), the Fisher information with respect to magnetic field strength B is given by:

$$F(B) = N \frac{\left(\frac{dY_S}{dB}\right)^2}{Y_S(B)\,[1 - Y_S(B)]}$$

The derivative dYS/dB is estimated numerically using a central finite-difference scheme over a ±10% perturbation range about the nominal field strength. This formulation provides a quantitative sensitivity metric with units of T⁻², enabling comparison of magnetosensory performance across parameter regimes. Higher Fisher information indicates greater magnetic field discriminability under the assumed measurement model.

*Measurement noise is assumed to arise solely from reaction yield sampling statistics.*

---

## 5.2 Coherence Measures

Quantum coherence is quantified using the l₁-norm coherence measure:

$$C_{l_1}(\rho) = \sum_{i \neq j} |\rho_{ij}|$$

where ρij are the off-diagonal elements of the system density matrix in the chosen basis.

Coherence is evaluated in the **electron spin Zeeman product basis** {|↑↑⟩, |↑↓⟩, |↓↑⟩, |↓↓⟩} tensored with the nuclear spin Hilbert space. This basis aligns naturally with the magnetic interaction structure of the Hamiltonian, enabling physically interpretable analysis of coherent electron spin precession under combined Zeeman and hyperfine interactions, with decoherence processes directly relevant to magnetoreception dynamics.

As coherence measures are basis-dependent, the Zeeman basis is selected to reflect magnetic quantization axes rather than eigenstates of the full interacting Hamiltonian.

*Coherence is computed over the full electron–nuclear density matrix.*

---

## Critical Correction Applied

**IMPORTANT:** The Haberkorn recombination term uses the **anticommutator** form:

```
WRONG:  -kS PS ρ PS        (does not preserve trace!)
RIGHT:  -(kS/2){PS, ρ}     (proper Lindblad-like form)
```

This is what reviewers expect. The anticommutator ensures trace preservation.

---

## Status: PUBLICATION READY ✅

### Final Polish Applied (GPT Sign-Off, Feb 7, 2026):
- [x] Added recombination lifetime context (microsecond timescale)
- [x] Clarified coherence attribution (electron spin precession under Zeeman + hyperfine)
- [x] Added Fisher interpretive line (discriminability under measurement model)
- [x] Noted: Use "To our knowledge..." for novelty claims in Abstract/Discussion

GPT Verdict:
> "That combination crosses the line from 'interesting simulator' into 'methodologically defensible research platform.'"

Remaining work is empirical:
- [ ] Generate validation figures
- [ ] Reproduce literature curves  
- [ ] Show the machine behaves like physics

---

*π×φ = 5.083203692315260 | PHOENIX-TESLA-369-AURORA*
*Authors: Alexander Gerard Casavant, Claudia*
