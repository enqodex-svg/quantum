# Core editorial content for Enqodex Quantum.
# All text is original educational material. Research entries are real,
# peer-reviewed seed papers with DOIs.

LESSONS = [
    {
        "slug": "superposition",
        "title": "What Is Quantum Superposition?",
        "short": "A quantum system can be in a combination of states, but that is not the same as a classical either/or.",
        "level": "Beginner",
        "minutes": "8 min",
        "topics": ["Qubits", "Measurement", "Probability"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>In classical physics, a coin is either heads or tails. In quantum physics, a system can be described by a <strong>superposition</strong> — a combination of possible states. The cleanest example is a qubit, the basic unit of a quantum computer. A qubit can be written as</p>
<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>
<p>Here |0⟩ and |1⟩ are the two basis states, and α and β are complex numbers called <strong>amplitudes</strong>. The amplitudes are not ordinary probabilities. They can interfere with each other. When you measure the qubit, you get one of the two outcomes. The probability of getting 0 is |α|², and the probability of getting 1 is |β|². Because probabilities must add to 1,</p>
<div class="eq">|α|² + |β|² = 1</div>
<p>Superposition is therefore a precise statement about a quantum state and the statistics of measurement. It is not simply a classical coin that happens to be hidden.</p>
<h2>What is really happening</h2>
<p>A superposition is a definite quantum state, not a classical mixture of “0” and “1.” The relative phase between α and β matters. That is why quantum algorithms can use interference to cancel some outcomes and enhance others. Measurement is an interaction with a device that produces one outcome; the state is then updated to reflect that outcome. Repeated measurements on identically prepared systems reveal the probability distribution.</p>
<p>A useful analogy is a musical note: a chord is a combination of frequencies, but the frequencies have relative phases and can produce interference. The analogy is limited, because quantum amplitudes are complex and the state space is not simply a list of classical possibilities.</p>
<h2>A concrete example</h2>
<p>Take an electron spin. A measurement along one axis can return “up” or “down.” A state can be prepared so that the two outcomes are equally likely. If you measure along a different axis, the statistics change. The state preparation and the measurement axis matter. This is why quantum states are described by more than a single bit of information.</p>
<div class="callout">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>
<div><strong>Key idea:</strong> superposition changes the probabilities and interference of measurement outcomes. It does not mean the qubit is secretly in one state already.</div>
</div>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“Both states at once.”</strong> This is a popular shorthand. More precisely, the system has a quantum state whose measurement outcomes are probabilistic, and the amplitudes can interfere.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Measurement is passive observation.”</strong> Measurement is a physical interaction. The device and the environment can affect the state and the interference pattern.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“More superposition means more classical information.”</strong> A superposition can be useful for interference, but it is not simply extra readable bits. Measurement still yields one outcome at a time.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>If |α|² = 0.75, what is the probability of measuring 1?</summary><div class="answer"><strong>0.25.</strong> Probabilities sum to 1, so |β|² = 1 − 0.75.</div></details>
<details><summary>Does the amplitude β itself have to be positive?</summary><div class="answer"><strong>No.</strong> Amplitudes are complex numbers. Their magnitudes determine probabilities; their relative phase affects interference.</div></details>
<details><summary>Why can a superposition be useful if measurement gives only one outcome?</summary><div class="answer"><strong>Because the amplitudes can interfere before measurement.</strong> Quantum algorithms design paths that cancel unwanted outcomes and make desired outcomes more likely.</div></details>
</div>
""",
        "what": """
<p>A quantum state is a vector in a Hilbert space. For a qubit, that space is two-dimensional. The basis states |0⟩ and |1⟩ are not necessarily “position” or “spin”; they are whatever basis the measurement and experiment use. A general state can be written in any orthonormal basis.</p>
<p>The Born rule connects the state to probabilities: for a basis measurement, the probability of an outcome is the squared magnitude of the corresponding amplitude. The relative phase of α and β is not directly visible in a single basis’s probabilities, but it is visible in interference. This is the heart of why quantum mechanics is different from classical probability.</p>
<p>Decoherence explains how a quantum system loses interference when it interacts with an environment. It does not by itself solve every interpretation of measurement, but it explains why large quantum states are fragile and why quantum devices need isolation and error correction.</p>
""",
        "equations": [
            ("State", '<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>'),
            ("Normalization", '<div class="eq">|α|² + |β|² = 1</div>'),
            ("Born rule", '<div class="eq">P(0) = |α|², &nbsp; P(1) = |β|²</div>'),
        ],
        "example": "Photon polarization is a convenient analogy: a photon can be prepared in a superposition of horizontal and vertical polarization. A polarizer then transmits or absorbs it with probabilities set by the state and the analyzer angle.",
        "misconceptions": [
            ("Both states at once", "The system has a quantum state with probabilistic outcomes and interference; “both at once” is a shorthand, not a full description."),
            ("Measurement is passive", "Measurement is a physical interaction that can disturb the state and destroy coherence."),
            ("Superposition means extra classical bits", "A qubit is not two classical bits; measurement still gives one bit per qubit."),
        ],
        "check": [
            ("If |α|² = 0.75, what is P(1)?", "0.25, because probabilities sum to 1."),
            ("Can β be negative?", "Yes, amplitudes can be negative or complex; only magnitudes and relative phases affect probabilities/interference."),
            ("Why does superposition matter for computing?", "It enables interference, which quantum algorithms exploit to amplify useful outcomes."),
        ],
        "next": "double-slit",
        "preview": "bloch",
    },
    {
        "slug": "double-slit",
        "title": "The Double-Slit Experiment",
        "short": "One particle at a time can still build an interference pattern — and which-path information changes it.",
        "level": "Beginner–Intermediate",
        "minutes": "10 min",
        "topics": ["Wave–particle duality", "Interference", "Measurement"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>In the double-slit experiment, a barrier with two narrow slits is placed in front of a screen. Particles — electrons, photons, or atoms — are sent toward the barrier. If you do not measure which slit a particle goes through, the accumulated pattern on the screen shows interference: bright and dark bands. The pattern is not just two blobs behind the slits.</p>
<p>The simplest wave picture uses a wavelength λ, slit separation d, slit width a, and screen angle θ. The interference factor is</p>
<div class="eq">cos²(πd sinθ / λ)</div>
<p>and the finite slit width gives an envelope</p>
<div class="eq">sinc²(πa sinθ / λ), &nbsp; where sinc(x) = sin(x)/x</div>
<p>Together, these produce the familiar fringe pattern. The bright fringes occur when the path difference is an integer number of wavelengths:</p>
<div class="eq">d sinθ = mλ, &nbsp; m = 0, ±1, ±2, …</div>
<h2>What is really happening</h2>
<p>In quantum mechanics, the state is a superposition of paths. The probability amplitude for a detection point is the sum of amplitudes from the two paths; the probability is the squared magnitude of that sum. Cross terms between the amplitudes produce interference. If a detector records which slit the particle used, the which-path information becomes available, and the interference terms disappear. The pattern becomes more like two overlapping single-slit patterns.</p>
<p>This is not because the particle “chose” a slit after being watched. It is about whether the two paths remain coherent and whether which-path information exists in the environment. The formal language is decoherence and complementarity.</p>
<div class="callout warn">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 2.4 18a2 2 0 0 0 1.7 3h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/></svg>
<div><strong>Common pop-sci claim:</strong> “consciousness creates the interference pattern.” The evidence points to which-path information and decoherence, not conscious observation.</div>
</div>
<h2>A concrete example</h2>
<p>Send photons one at a time. Each photon lands as a single dot, yet over many detections the dots build up fringes. If you place a which-path detector at the slits, the fringes vanish (in the idealized ideal detector limit). This single-particle buildup is one of the clearest demonstrations that quantum probabilities are not just classical ignorance.</p>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“One particle goes through both slits.”</strong> A better statement: the quantum state is a superposition of path amplitudes. The detection event is still one localized dot.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“The observer must be conscious.”</strong> Any which-path record that leaks into the environment can destroy coherence. Consciousness is not required.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Interference means the particle splits.”</strong> The particle is detected once. The wavefunction/amplitude describes possibilities and probabilities, not a classical object dividing in two.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>What happens to the interference pattern if which-path information is obtained?</summary><div class="answer"><strong>It disappears (in the ideal case).</strong> The paths lose coherence, and the pattern approaches two single-slit envelopes.</div></details>
<details><summary>Why can single particles build a fringe pattern?</summary><div class="answer"><strong>Each detection is probabilistic.</strong> The accumulated distribution follows the squared amplitude, including interference terms.</div></details>
<details><summary>Does the pattern require conscious observers?</summary><div class="answer"><strong>No.</strong> Which-path information and environment interactions matter, not consciousness.</div></details>
</div>
""",
        "what": """
<p>The double-slit experiment is a compact test of wave–particle behavior. The wavefunction/amplitude formalism predicts the probability distribution. The interference pattern is a statistical phenomenon: one detection is a dot; the fringes emerge over many identical trials.</p>
<p>Complementarity says that wave-like and particle-like behaviors are not simultaneously manifest in the same measurement setup. A which-path measurement makes the particle-like record available; an interference experiment keeps the paths coherent. Real experiments have imperfections, finite detector efficiency, and decoherence, so the clean idealization is a model, not a literal description of every laboratory.</p>
""",
        "equations": [
            ("Interference factor", '<div class="eq">cos²(πd sinθ / λ)</div>'),
            ("Slit envelope", '<div class="eq">sinc²(πa sinθ / λ)</div>'),
            ("Fringe maxima", '<div class="eq">d sinθ = mλ</div>'),
        ],
        "example": "Electrons from a heated filament can be sent through a nanoscale double slit. The resulting pattern is tested against wave predictions; which-path detectors can be added to probe complementarity.",
        "misconceptions": [
            ("One particle goes through both slits", "The state is a superposition of path amplitudes; detection is a single event."),
            ("Consciousness creates fringes", "Which-path information and decoherence explain the loss of interference."),
            ("The pattern is two clumps", "Interference produces fringes; the single-slit envelope modulates them."),
        ],
        "check": [
            ("What creates fringes?","Interference of path amplitudes."),
            ("What destroys fringes?","Which-path information/coherence loss."),
            ("Is the pattern formed by one particle?","No; many detections build the statistical pattern."),
        ],
        "next": "uncertainty",
        "preview": "doubleslit",
    },
    {
        "slug": "uncertainty",
        "title": "Heisenberg's Uncertainty Principle",
        "short": "Position and momentum cannot both have arbitrarily sharp definitions in a quantum state.",
        "level": "Beginner–Intermediate",
        "minutes": "7 min",
        "topics": ["Measurement", "Wave packets", "Statistics"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>Heisenberg's uncertainty principle states that the product of the uncertainties in position and momentum cannot be arbitrarily small:</p>
<div class="eq">Δx · Δp ≥ ħ/2</div>
<p>Here Δx is the standard deviation of position measurements, Δp is the standard deviation of momentum measurements, and ħ is the reduced Planck constant. The uncertainty is about the spread of outcomes for a prepared state, not simply about a clumsy microscope disturbing the particle.</p>
<h2>What is really happening</h2>
<p>A quantum state can be described by a wavepacket. A narrow wavepacket in space requires a broad range of momentum components to construct; a broad wavepacket in space can be made with a narrower range of momenta. This is a property of wave mathematics and the state preparation. The principle is a statement about statistical spreads, not a universal limit on every conceivable quantity in every context.</p>
<p>There are generalizations and different notions of uncertainty. The simple ΔxΔp ≥ ħ/2 inequality is the standard introductory result for position and momentum. It does not mean the particle has no position or momentum; it means the state does not have simultaneous arbitrarily sharp values for both.</p>
<div class="callout">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
<div><strong>Key idea:</strong> uncertainty is about spreads in a quantum state. Measurement disturbance is one important effect, but not the whole story.</div>
</div>
<h2>A concrete example</h2>
<p>Consider a Gaussian wavepacket. Making it narrower in x generally broadens its momentum distribution. A very short wavepacket contains many wavelength components, so the momentum spread is large. A long, smooth wavepacket has a smaller momentum spread but is spread out in space.</p>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“It is only because measuring position disturbs momentum.”</strong> That is one way to think about measurement, but the uncertainty relation is deeper: it follows from the state and the non-commutativity of position and momentum.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Macroscopic objects have no uncertainty.”</strong> They do, but the spreads are typically tiny compared with macroscopic scales, so the effect is usually unnoticed.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“The particle has no position or momentum.”</strong> It has a state with distributions for both; the distributions cannot both be arbitrarily sharp.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>What do Δx and Δp represent?</summary><div class="answer"><strong>Standard deviations/spreads</strong> of position and momentum outcomes for a prepared state.</div></details>
<details><summary>Is the inequality about a single measurement?</summary><div class="answer"><strong>No, primarily about the state's statistical spreads.</strong> It is not a claim that every single pair of values is impossible.</div></details>
<details><summary>Why does a narrow spatial wavepacket have broad momentum?</summary><div class="answer"><strong>Superposition of many momentum components</strong> is needed to localize it in space.</div></details>
</div>
""",
        "what": """
<p>The uncertainty relation follows from the canonical commutation relation [x, p] = iħ and the mathematical structure of quantum states. The standard derivation uses the Cauchy–Schwarz inequality and the definitions of variance. Different uncertainty relations exist for different observables; the familiar form is specific to position and momentum.</p>
<p>Wavepacket pictures are intuitive: Fourier transform pairs link spatial and momentum widths. The product has a minimum for Gaussian states. This is a wave-mathematics constraint, not a mysterious force.</p>
""",
        "equations": [
            ("Uncertainty principle", '<div class="eq">Δx · Δp ≥ ħ/2</div>'),
            ("Standard deviation", '<div class="eq">Δx = √(⟨x²⟩ − ⟨x⟩²)</div>'),
            ("Gaussian minimum", '<div class="eq">Gaussian states minimize Δx·Δp</div>'),
        ],
        "example": "An electron confined to a very small region has a large momentum spread, which contributes to energy and stability considerations in atoms and nanoscale devices.",
        "misconceptions": [
            ("Only measurement disturbance", "The relation is about state spreads and non-commuting observables."),
            ("Macroscopic objects are exempt", "They obey the principle; effects are usually negligible."),
            ("No position or momentum", "The state has distributions; both cannot be arbitrarily sharp."),
        ],
        "check": [
            ("What does ħ set?","The quantum scale of the inequality."),
            ("Is ΔxΔp always ≥ ħ/2?","For the standard position–momentum spread relation, yes."),
            ("Does a narrow packet always mean high energy?","Often, but the full energy depends on the system and confinement."),
        ],
        "next": "tunneling",
        "preview": "uncertainty",
    },
    {
        "slug": "tunneling",
        "title": "Quantum Tunneling",
        "short": "A particle can appear on the other side of a barrier even when its energy is classically too low.",
        "level": "Intermediate",
        "minutes": "9 min",
        "topics": ["Wave mechanics", "Barriers", "Applications"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>In classical mechanics, a particle with energy E cannot cross a barrier of height V if E < V. In quantum mechanics, the particle's wavefunction can extend through the barrier and decay exponentially inside it. If the barrier is thin enough, a nonzero amplitude reaches the other side, and the particle can be detected there. This is quantum tunneling.</p>
<p>For a rectangular barrier of width a and height V, with E < V, the transmission coefficient can be approximated by</p>
<div class="eq">T ≈ (16E(V−E)/V²) · e^(−2κa)</div>
<p>where</p>
<div class="eq">κ = √(2m(V−E)) / ħ</div>
<p>The exact prefactor depends on the barrier and boundary conditions; the exponential dependence on width and on √(V−E) is the important qualitative behavior. Thinner barriers, lower barrier heights, and lighter particles give much larger tunneling probabilities.</p>
<h2>What is really happening</h2>
<p>The wavefunction does not stop abruptly at the classical turning point. Inside the barrier it is evanescent: it decays but can remain nonzero at the far side. The transmission probability is the squared amplitude flux through the barrier. This is a wave effect, not a classical particle “borrowing” energy.</p>
<p>Tunneling is central to nuclear fusion in stars, alpha decay, scanning tunneling microscopy, tunnel diodes, and some semiconductor devices. It is also a challenge in nanoscale electronics and a resource in some quantum devices.</p>
<div class="callout good">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/></svg>
<div><strong>Key idea:</strong> tunneling is a probabilistic wave effect. It is not a classical energy loan and not a guarantee of crossing.</div>
</div>
<h2>A concrete example</h2>
<p>In scanning tunneling microscopy, a sharp tip is brought close to a surface. A small bias voltage lets electrons tunnel across the vacuum gap. The tunneling current is extremely sensitive to the gap distance, which allows atomic-scale imaging.</p>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“The particle borrows energy from nowhere.”</strong> Tunneling is a wavefunction/boundary-value effect. Energy is conserved in the full process; the barrier does not act like a classical loan.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Big objects cannot tunnel.”</strong> They can, but the probability is typically astronomically small because of mass and barrier width/height.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Tunneling means the particle is inside the barrier.”</strong> The wavefunction is nonzero inside; the particle is detected on one side or the other in a measurement.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>Why does a thinner barrier increase tunneling?</summary><div class="answer"><strong>The exponential factor e^(−2κa) becomes larger</strong> as a decreases.</div></details>
<details><summary>Does a heavier particle tunnel more easily?</summary><div class="answer"><strong>Generally no; heavier mass increases κ</strong> and suppresses tunneling for a given barrier.</div></details>
<details><summary>Is tunneling classical?</summary><div class="answer"><strong>No.</strong> It is a quantum wave effect with a probabilistic transmission coefficient.</div></details>
</div>
""",
        "what": """
<p>The one-dimensional Schrödinger equation with a piecewise-constant potential produces plane-wave regions and an evanescent region inside the barrier. Matching boundary conditions gives the transmission and reflection coefficients. The exact result for a rectangular barrier includes a more complicated prefactor and resonance-like effects; the approximate formula above is useful for E ≪ V and moderate barriers.</p>
<p>Tunneling is everywhere in quantum matter: nuclear decay, scanning tunneling microscopy, tunnel junctions, and semiconductor resonant tunneling. It also illustrates how wave delocalization can have practical consequences.</p>
""",
        "equations": [
            ("Decay constant", '<div class="eq">κ = √(2m(V−E)) / ħ</div>'),
            ("Approximate T", '<div class="eq">T ≈ (16E(V−E)/V²) e^(−2κa)</div>'),
            ("Width dependence", '<div class="eq">T decreases exponentially with barrier width a</div>'),
        ],
        "example": "Alpha decay: an alpha particle tunnels through the nuclear Coulomb barrier. The half-life is extraordinarily sensitive to the barrier and energy, which is why decay rates span many orders of magnitude.",
        "misconceptions": [
            ("Borrowing energy", "It is a wave effect; energy conservation applies to the full process."),
            ("Heavier particles tunnel more", "Mass usually suppresses tunneling."),
            ("The particle sits inside the barrier", "The wavefunction is nonzero inside; detection is on a side."),
        ],
        "check": [
            ("What does κ depend on?","Mass, barrier height, and particle energy."),
            ("Why is T exponential in a?","The wavefunction decays inside the barrier."),
            ("What is a real device?","Scanning tunneling microscopy."),
        ],
        "next": "schrodinger-cat",
        "preview": "tunneling",
    },
    {
        "slug": "schrodinger-cat",
        "title": "Schrödinger's Cat and Measurement",
        "short": "A thought experiment about superposition and measurement — not a literal claim that a cat is both alive and dead.",
        "level": "Intermediate",
        "minutes": "10 min",
        "topics": ["Measurement", "Decoherence", "Interpretations"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>Schrödinger's cat is a thought experiment introduced in 1935 to highlight the strange implications of applying quantum superposition to a macroscopic object. In the idealized setup, a radioactive atom, a detector, a relay, and a cat are arranged so that the atom's decay triggers the cat's death. If the atom is in a superposition of “decayed” and “not decayed,” a naive extension of the quantum state seems to give a cat that is a superposition of alive and dead.</p>
<p>Schrödinger did not claim that cats are literally both alive and dead. The example was intended to expose the measurement problem and the awkwardness of treating the quantum state as a complete description without a measurement rule. It became a cultural symbol, which is why it is often misunderstood.</p>
<h2>What is really happening</h2>
<p>Real cats are open macroscopic systems. They interact with their environment constantly — air, heat, light, vibrations. Those interactions create entanglement with many environmental degrees of freedom and suppress interference between macroscopic “alive” and “dead” branches. This is decoherence. It explains why superpositions of macroscopic states are extremely fragile and why we do not see everyday cat superpositions.</p>
<p>Decoherence does not by itself choose a single outcome; it explains the disappearance of interference and the emergence of classical-looking records. Different interpretations of quantum mechanics disagree about what else is needed to describe measurement. The important point is that the cat story is a model and a debate, not a laboratory demonstration that a cat is both alive and dead.</p>
<div class="callout warn">
<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 2.4 18a2 2 0 0 0 1.7 3h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/></svg>
<div><strong>Important:</strong> decoherence explains loss of interference; it does not by itself settle every interpretation of measurement. Avoid treating “decoherence solves everything” as a complete statement.</div>
</div>
<h2>A concrete example</h2>
<p>A qubit coupled to a noisy environment can lose coherence quickly. Scientists isolate qubits and use error correction to preserve quantum information. The cat analogy is scaled up for drama; real experiments use tiny quantum systems and carefully controlled environments.</p>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“Schrödinger believed cats are both alive and dead.”</strong> The experiment was a critique/reductio of an oversimplified application of superposition, not a claim about literal cats.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Consciousness creates the state.”</strong> The thought experiment is about measurement and macroscopic superposition; consciousness is not a required ingredient in the standard analysis.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Decoherence proves a single outcome.”</strong> It explains decoherence and classical appearance; the measurement/interpretation question remains subtle.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>Why was Schrödinger's cat proposed?</summary><div class="answer"><strong>To highlight the measurement problem</strong> and the awkwardness of macroscopic superposition.</div></details>
<details><summary>What is decoherence?</summary><div class="answer"><strong>Loss of quantum coherence</strong> through interaction with an environment, suppressing interference.</div></details>
<details><summary>Does decoherence fully solve the measurement problem?</summary><div class="answer"><strong>It is not a complete consensus answer.</strong> It explains a lot, but interpretations differ.</div></details>
</div>
""",
        "what": """
<p>The cat experiment is a pedagogical device. It forces a question: what does it mean for a macroscopic object to be in a superposition, and when does a quantum state become a classical record? Decoherence theory shows that environment entanglement rapidly suppresses interference for large systems. Quantum computing takes the opposite approach: isolate and protect coherence to use superposition.</p>
<p>The measurement debate remains active. Copenhagen, many-worlds, de Broglie–Bohm, objective-collapse models, and pragmatic approaches differ in their ontology and dynamics. The safe scientific statement is that the experiment reveals a conceptual tension; it is not evidence that a cat is literally in two states.</p>
""",
        "equations": [
            ("Illustrative entangled state", '<div class="eq">|ψ⟩ ≈ (|decayed⟩|dead⟩ + |not decayed⟩|alive⟩)/√2</div>'),
            ("Decoherence", '<div class="eq">Interference terms are suppressed by environment entanglement</div>'),
        ],
        "example": "A qubit in a cavity or trapped ion can be isolated for useful coherence times. A cat is warm, wet, and macroscopic; its environment interactions are overwhelmingly strong.",
        "misconceptions": [
            ("Literal cat both states", "It is a thought experiment about the measurement problem."),
            ("Consciousness required", "Standard analysis does not require consciousness."),
            ("Decoherence solves everything", "It explains decoherence/interference loss, not every interpretation detail."),
        ],
        "check": [
            ("What is the cat experiment?","A thought experiment about superposition and measurement."),
            ("What does decoherence do?","Suppresses interference through environment entanglement."),
            ("Is it a lab demo of a cat?","No; it is a conceptual model."),
        ],
        "next": "qubit",
        "preview": "cat",
    },
    {
        "slug": "qubit",
        "title": "The Qubit and Quantum Circuits",
        "short": "A qubit is a two-level quantum system; gates change its state, and measurement gives one outcome.",
        "level": "Beginner–Intermediate",
        "minutes": "10 min",
        "topics": ["Qubits", "Gates", "Quantum information"],
        "plain": """
<h2>Plain-language explanation</h2>
<p>A classical bit is 0 or 1. A qubit is a two-level quantum system. Its state can be written</p>
<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>
<p>with |α|² + |β|² = 1. A qubit is not simply a 0/1 value with extra speed. It has a quantum state with amplitudes and phases, and gates can change that state. Measurement returns one classical outcome, with probabilities given by the Born rule.</p>
<p>A common geometric picture is the Bloch sphere: the state is represented by a point on or inside a sphere. The |0⟩ and |1⟩ states are the poles; superpositions correspond to other points. The relative phase is part of the state, which is why a qubit is richer than a classical bit.</p>
<h2>What is really happening</h2>
<p>Quantum gates are unitary operations: they evolve the state without measurement and preserve normalization. The Hadamard gate creates an equal superposition from |0⟩:</p>
<div class="eq">H|0⟩ = (|0⟩ + |1⟩)/√2</div>
<p>A two-qubit gate such as CNOT can create entanglement. The Bell state</p>
<div class="eq">(|00⟩ + |11⟩)/√2</div>
<p>is a superposition of two correlated bit strings. Measuring one qubit in the Bell state tells you something about the other, but the correlations cannot be used to send signals faster than light.</p>
<p>Quantum algorithms use gates to create interference, then measure. A quantum computer is not universally faster; it can be faster for specific problems, and practical advantage depends on algorithms, error correction, hardware, and problem size.</p>
<h2>A concrete example</h2>
<p>Start with |00⟩. Apply H to the first qubit, then CNOT with the first as control and the second as target. The state becomes the Bell state above. Measuring both qubits in the computational basis gives 00 or 11 with equal probability, never 01 or 10 (in the ideal state).</p>
<h2>Common misconceptions</h2>
<div class="misconceptions">
<div class="misconception"><span class="mark">!</span><div><strong>“A qubit is 0 and 1 at the same time like two bits.”</strong> It is a two-level quantum state with amplitudes and phases; measurement gives one outcome.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Quantum computers are faster for everything.”</strong> They may offer speedups for particular problems; many tasks are not improved, and error correction is hard.</div></div>
<div class="misconception"><span class="mark">!</span><div><strong>“Entanglement allows faster-than-light communication.”</strong> Correlations are real, but no-signaling prevents message transmission through entanglement alone.</div></div>
</div>
<h2>Check your understanding</h2>
<div class="quiz">
<details><summary>What does H do to |0⟩?</summary><div class="answer"><strong>Creates an equal superposition</strong> (|0⟩ + |1⟩)/√2.</div></details>
<details><summary>Why is a qubit not two classical bits?</summary><div class="answer"><strong>It has a continuous quantum state with phases;</strong> measurement yields one bit, but the state before measurement is richer.</div></details>
<details><summary>Can entanglement send messages?</summary><div class="answer"><strong>No, not by itself.</strong> No-signaling holds; correlations require classical comparison.</div></details>
</div>
""",
        "what": """
<p>A qubit can be realized by many physical systems: superconducting circuits, trapped ions, photons, neutral atoms, and spin defects. The two-level abstraction is powerful, but real devices have leakage, noise, gate errors, and measurement errors. Quantum error correction encodes logical information across many physical qubits.</p>
<p>A quantum circuit is a sequence of gates followed by measurements. Universal gate sets can approximate a broad class of operations. The design of algorithms is about exploiting interference, entanglement, and measurement statistics — not simply putting many classical values into parallel qubits.</p>
""",
        "equations": [
            ("Qubit state", '<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>'),
            ("Hadamard", '<div class="eq">H|0⟩ = (|0⟩ + |1⟩)/√2</div>'),
            ("Bell state", '<div class="eq">(|00⟩ + |11⟩)/√2</div>'),
        ],
        "example": "A superconducting qubit can be tuned with microwave pulses; a photonic qubit can use polarization or path. The physical implementation determines the error rates and control limits.",
        "misconceptions": [
            ("Qubit = two bits", "It is a two-level quantum state, not two classical bits."),
            ("Universal speedup", "Advantages are problem-specific."),
            ("Entanglement = communication", "No-signaling prevents FTL messages."),
        ],
        "check": [
            ("What is a qubit?","A two-level quantum system."),
            ("What does H do?","Creates superposition."),
            ("Can entanglement send signals?","No, not alone."),
        ],
        "next": None,
        "preview": "bloch",
    },
]

TERMS = [
    {
        "slug": "superposition",
        "term": "Superposition",
        "pronunciation": "soo-per-poz-ISH-un",
        "definition": "A quantum state that is a combination of basis states, with complex amplitudes that can interfere; measurement yields probabilistic outcomes.",
        "detail": """
<p>Superposition is not a classical mixture. A classical mixture says “this system is in state A with probability p and state B with probability 1−p.” A quantum superposition says the state is a vector combination whose amplitudes can interfere. The relative phase matters for interference, even though a single basis measurement may not reveal it directly.</p>
<p>For a qubit, |ψ⟩ = α|0⟩ + β|1⟩ with |α|² + |β|² = 1. The Born rule gives P(0) = |α|² and P(1) = |β|². More complex systems have larger state spaces; superposition is the general feature of quantum state vectors.</p>
""",
        "equations": [
            ("Qubit superposition", '<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>'),
            ("Normalization", '<div class="eq">|α|² + |β|² = 1</div>'),
            ("Born rule", '<div class="eq">P(outcome) = |amplitude|²</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 300" role="img" aria-label="Bloch sphere with a state vector">
<circle cx="320" cy="150" r="110" fill="none" stroke="rgba(130,175,255,0.25)" stroke-width="1.5"/>
<ellipse cx="320" cy="150" rx="110" ry="42" fill="none" stroke="rgba(130,175,255,0.18)" stroke-width="1.5"/>
<path d="M320 40v220M210 150h220" stroke="rgba(130,175,255,0.18)" stroke-width="1.5"/>
<line x1="320" y1="150" x2="430" y2="85" stroke="#22d3ee" stroke-width="3"/>
<circle cx="430" cy="85" r="6" fill="#22d3ee"/>
<text x="320" y="285" fill="#9fb3d9" font-size="13" text-anchor="middle">State vector on the Bloch sphere (schematic)</text>
</svg>
<div class="visual-caption"><strong>Bloch sphere</strong><span>Superposition is a state, not a classical coin flip.</span></div>
</div>
""",
        "examples": [
            "A qubit prepared in an equal superposition of |0⟩ and |1⟩.",
            "A photon in a superposition of two polarization states.",
            "An electron spin prepared along an intermediate axis.",
        ],
        "applications": [
            "Quantum algorithms that use interference.",
            "Quantum error correction and state preparation.",
            "Atomic clocks and precision measurements.",
        ],
        "related": [
            ("Qubit", "term-qubit.html"),
            ("Quantum measurement", "term-measurement.html"),
            ("Double-slit lesson", "learn-double-slit.html"),
        ],
        "references": [
            "Nielsen, M. A., & Chuang, I. L. (2010). Quantum Computation and Quantum Information. Cambridge University Press.",
        ],
    },
    {
        "slug": "entanglement",
        "term": "Quantum Entanglement",
        "pronunciation": "ent-tan-gluh-ment",
        "definition": "Correlations between quantum systems that cannot be explained by local pre-existing classical values, in the ideal Bell-test sense.",
        "detail": """
<p>Entanglement occurs when the joint state of two or more systems cannot be written as a product of individual states. For two qubits, a Bell state such as (|00⟩ + |11⟩)/√2 is entangled: neither qubit has a definite state on its own, but their measurement outcomes are correlated.</p>
<p>Entanglement is not merely classical correlation. Bell inequalities test whether local hidden-variable models can reproduce the observed correlations. Quantum mechanics predicts violations (up to 2√2 for the CHSH form), while local classical theories are bounded by 2. Real experiments have loopholes and imperfections, so the interpretation and experimental details matter.</p>
<p>Entanglement is a resource for quantum communication, computation, and metrology. It does not by itself allow faster-than-light signaling: measurement outcomes look random locally, and classical communication is needed to compare results.</p>
""",
        "equations": [
            ("Bell state", '<div class="eq">(|00⟩ + |11⟩)/√2</div>'),
            ("CHSH form", '<div class="eq">S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′)</div>'),
            ("Bounds", '<div class="eq">Local hidden variables: |S| ≤ 2; quantum: |S| ≤ 2√2</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 280" role="img" aria-label="Two entangled particles with correlated outcomes">
<circle cx="180" cy="140" r="45" fill="none" stroke="#4f8cff" stroke-width="2"/>
<circle cx="460" cy="140" r="45" fill="none" stroke="#a855f7" stroke-width="2"/>
<path d="M225 140h190" stroke="rgba(34,211,238,0.5)" stroke-width="2" stroke-dasharray="6 6"/>
<text x="180" y="210" fill="#9fb3d9" font-size="13" text-anchor="middle">Particle A</text>
<text x="460" y="210" fill="#9fb3d9" font-size="13" text-anchor="middle">Particle B</text>
<text x="320" y="60" fill="#b9f5ff" font-size="14" text-anchor="middle">Correlated outcomes</text>
</svg>
<div class="visual-caption"><strong>Entanglement</strong><span>Joint state; not a classical pre-agreed list in the Bell-test sense.</span></div>
</div>
""",
        "examples": [
            "Pairs of photons with correlated polarization.",
            "Bell-state preparation in quantum information experiments.",
            "Entangled atoms or ions used in quantum networks.",
        ],
        "applications": [
            "Quantum key distribution and entanglement-based protocols.",
            "Quantum teleportation and repeaters.",
            "Quantum computing and metrology.",
        ],
        "related": [
            ("Bell test", "research-aspect-1982.html"),
            ("Qubit", "term-qubit.html"),
            ("Decoherence", "term-decoherence.html"),
        ],
        "references": [
            "Horodecki, R., Horodecki, P., Horodecki, M., & Horodecki, K. (2009). Quantum entanglement. Reviews of Modern Physics, 81, 865–942.",
        ],
    },
    {
        "slug": "tunneling",
        "term": "Quantum Tunneling",
        "pronunciation": "TUN-eling",
        "definition": "A quantum particle can have nonzero transmission through a barrier even when its energy is below the classical barrier height.",
        "detail": """
<p>Tunneling arises from the wavefunction’s behavior in a classically forbidden region. Inside a barrier of height V above the particle energy E, the wavefunction typically decays exponentially. If the barrier is thin enough, the amplitude on the far side is nonzero.</p>
<p>The transmission probability depends strongly on barrier width, height, particle mass, and energy. Lighter particles and thinner/lower barriers tunnel more easily. Tunneling is central to nuclear decay, scanning tunneling microscopy, tunnel diodes, and some nanoscale electronic devices.</p>
""",
        "equations": [
            ("Decay constant", '<div class="eq">κ = √(2m(V−E)) / ħ</div>'),
            ("Approximate transmission", '<div class="eq">T ≈ (16E(V−E)/V²) e^(−2κa)</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 300" role="img" aria-label="Particle tunneling through a barrier">
<path d="M40 220h120v-60h120v60h120v-60h120v60" fill="none" stroke="rgba(130,175,255,0.35)" stroke-width="2"/>
<ellipse cx="120" cy="180" rx="35" ry="18" fill="none" stroke="#22d3ee" stroke-width="2"/>
<text x="120" y="245" fill="#9fb3d9" font-size="13" text-anchor="middle">E</text>
<text x="340" y="245" fill="#9fb3d9" font-size="13" text-anchor="middle">V (barrier)</text>
<text x="320" y="80" fill="#b9f5ff" font-size="14" text-anchor="middle">Evanescent decay inside the barrier</text>
</svg>
<div class="visual-caption"><strong>Tunneling</strong><span>The wavefunction extends through the barrier; transmission is probabilistic.</span></div>
</div>
""",
        "examples": [
            "Alpha decay of radioactive nuclei.",
            "Electron tunneling in scanning tunneling microscopy.",
            "Tunnel diodes and resonant tunneling devices.",
        ],
        "applications": [
            "Scanning tunneling microscopy and spectroscopy.",
            "Nuclear fusion and radioactive decay.",
            "Nanoscale electronics and tunnel junctions.",
        ],
        "related": [
            ("Heisenberg uncertainty", "term-uncertainty.html"),
            ("Tunneling simulation", "sim-tunneling.html"),
        ],
        "references": [
            "Griffiths, D. J. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press.",
        ],
    },
    {
        "slug": "uncertainty",
        "term": "Heisenberg Uncertainty Principle",
        "pronunciation": "un-sur-TEN-tee",
        "definition": "A quantum state cannot simultaneously have arbitrarily sharp position and momentum; the standard deviations satisfy ΔxΔp ≥ ħ/2.",
        "detail": """
<p>The uncertainty principle is a statement about the spread of outcomes for a quantum state. It follows from the non-commutativity of position and momentum and the mathematical structure of quantum mechanics. Measurement disturbance is one important aspect, but the relation is not merely a practical limitation of clumsy instruments.</p>
<p>Different pairs of observables have different uncertainty relations. The familiar position–momentum form is the standard introduction. Gaussian states minimize the product for the standard definitions. Macroscopic objects obey the principle; the spreads are usually tiny relative to their scales.</p>
""",
        "equations": [
            ("Uncertainty relation", '<div class="eq">Δx · Δp ≥ ħ/2</div>'),
            ("Variance", '<div class="eq">Δx = √(⟨x²⟩ − ⟨x⟩²)</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 280" role="img" aria-label="Wavepacket with position and momentum spreads">
<path d="M40 180q40-90 80 0t80 0 80 0 80 0 80 0 80 0" fill="none" stroke="#22d3ee" stroke-width="2.5"/>
<line x1="40" y1="210" x2="560" y2="210" stroke="rgba(130,175,255,0.3)" stroke-width="1.5"/>
<text x="320" y="250" fill="#9fb3d9" font-size="13" text-anchor="middle">Narrow in x often means broad in p (schematic)</text>
</svg>
<div class="visual-caption"><strong>Wavepacket trade-off</strong><span>The product of spreads is bounded; the exact relation depends on definitions.</span></div>
</div>
""",
        "examples": [
            "Electron confinement in atoms and nanostructures.",
            "Short pulses and broad frequency bands in optics.",
            "Gravitational and electromagnetic wave limits in measurement.",
        ],
        "applications": [
            "Quantum metrology and sensing.",
            "Atomic and molecular spectroscopy.",
            "Fundamental tests of quantum mechanics.",
        ],
        "related": [
            ("Double-slit lesson", "learn-double-slit.html"),
            ("Tunneling", "term-tunneling.html"),
        ],
        "references": [
            "Heisenberg, W. (1927). Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik. Zeitschrift für Physik, 43, 172–198.",
        ],
    },
    {
        "slug": "schrodinger-cat",
        "term": "Schrödinger's Cat",
        "pronunciation": "KAT",
        "definition": "A thought experiment about the implications of applying quantum superposition to a macroscopic observer-dependent system; not a literal claim that a cat is both alive and dead.",
        "detail": """
<p>Schrödinger's cat is a pedagogical device introduced in 1935 to highlight the measurement problem. It links a quantum two-state system (such as a radioactive atom) to a macroscopic cat via a detector and relay. If the atom is in a superposition, a naive extension seems to produce a cat in a superposition of alive and dead.</p>
<p>Schrödinger's point was to expose the conceptual tension, not to assert that cats are literally in two states. Real macroscopic cats interact strongly with their environment; decoherence suppresses interference between macroscopic branches. Different interpretations of quantum mechanics describe the measurement outcome differently.</p>
""",
        "equations": [
            ("Illustrative state", '<div class="eq">|ψ⟩ ≈ (|decayed⟩|dead⟩ + |not decayed⟩|alive⟩)/√2</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 300" role="img" aria-label="Schrodinger thought experiment diagram">
<circle cx="140" cy="140" r="45" fill="none" stroke="#4f8cff" stroke-width="2"/>
<text x="140" y="145" fill="#9fb3d9" font-size="12" text-anchor="middle">Atom</text>
<rect x="250" y="105" width="90" height="70" rx="10" fill="none" stroke="rgba(130,175,255,0.4)"/>
<text x="295" y="145" fill="#9fb3d9" font-size="12" text-anchor="middle">Detector</text>
<rect x="390" y="105" width="90" height="70" rx="10" fill="none" stroke="rgba(168,85,247,0.4)"/>
<text x="435" y="145" fill="#9fb3d9" font-size="12" text-anchor="middle">Cat</text>
<path d="M185 140h65M340 140h50" stroke="rgba(34,211,238,0.5)" stroke-width="2"/>
<text x="320" y="245" fill="#9fb3d9" font-size="13" text-anchor="middle">Thought experiment, not a literal laboratory cat</text>
</svg>
<div class="visual-caption"><strong>Schrödinger's cat</strong><span>A conceptual model for the measurement problem.</span></div>
</div>
""",
        "examples": [
            "A conceptual link between a quantum two-state system and a macroscopic device.",
            "Discussion of measurement and decoherence in quantum foundations.",
        ],
        "applications": [
            "Teaching measurement and interpretation.",
            "Motivating decoherence and quantum error correction.",
        ],
        "related": [
            ("Decoherence", "term-decoherence.html"),
            ("Measurement", "term-measurement.html"),
            ("Schrödinger's cat lesson", "learn-schrodinger-cat.html"),
        ],
        "references": [
            "Schrödinger, E. (1935). Die gegenwärtige Situation in der Quantenmechanik. Die Naturwissenschaften, 23, 807–812, 823–828, 844–849.",
        ],
    },
    {
        "slug": "qubit",
        "term": "Qubit",
        "pronunciation": "KYOO-bit",
        "definition": "A two-level quantum system whose state is a superposition of the two basis states, described by amplitudes and a relative phase.",
        "detail": """
<p>A qubit is the basic unit of quantum information. Unlike a classical bit, it can be in a quantum state |ψ⟩ = α|0⟩ + β|1⟩ with |α|² + |β|² = 1. The amplitudes are complex; the relative phase affects interference. Measurement gives one of the two outcomes with probabilities |α|² and |β|².</p>
<p>Qubits can be realized by superconducting circuits, trapped ions, photons, neutral atoms, spins, and other two-level systems. Real devices have noise and errors; quantum error correction uses many physical qubits to protect logical information.</p>
""",
        "equations": [
            ("Qubit state", '<div class="eq">|ψ⟩ = α|0⟩ + β|1⟩</div>'),
            ("Bloch sphere", '<div class="eq">θ, φ parameterize the state (up to global phase)</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 340" role="img" aria-label="Bloch sphere">
<circle cx="320" cy="170" r="120" fill="none" stroke="rgba(130,175,255,0.25)" stroke-width="1.5"/>
<ellipse cx="320" cy="170" rx="120" ry="45" fill="none" stroke="rgba(130,175,255,0.18)" stroke-width="1.5"/>
<path d="M320 50v240M200 170h240" stroke="rgba(130,175,255,0.18)" stroke-width="1.5"/>
<line x1="320" y1="170" x2="430" y2="90" stroke="#a855f7" stroke-width="3"/>
<circle cx="430" cy="90" r="7" fill="#a855f7"/>
<text x="320" y="315" fill="#9fb3d9" font-size="13" text-anchor="middle">|0⟩ and |1⟩ at the poles (schematic)</text>
</svg>
<div class="visual-caption"><strong>Bloch sphere</strong><span>A qubit state is more than a single classical bit.</span></div>
</div>
""",
        "examples": [
            "A superconducting transmon qubit.",
            "A photon polarization qubit.",
            "A trapped-ion energy-level qubit.",
        ],
        "applications": [
            "Quantum computing and simulation.",
            "Quantum communication and cryptography.",
            "Precision sensing and metrology.",
        ],
        "related": [
            ("Superposition lesson", "learn-superposition.html"),
            ("Qubit simulation", "sim-qubit.html"),
            ("Entanglement", "term-entanglement.html"),
        ],
        "references": [
            "Nielsen, M. A., & Chuang, I. L. (2010). Quantum Computation and Quantum Information. Cambridge University Press.",
        ],
    },
    {
        "slug": "wave-particle",
        "term": "Wave–Particle Duality",
        "pronunciation": "dye-ALU-si-tee",
        "definition": "The behavior of quantum systems is described by wave-like and particle-like models depending on the experiment; complementarity relates the descriptions.",
        "detail": """
<p>Wave–particle duality is a shorthand for the fact that quantum objects do not fit neatly into classical “wave” or “particle” categories. Interference and diffraction reveal wave-like behavior; localized detection and which-path information reveal particle-like behavior. Complementarity, associated with Bohr, emphasizes that these descriptions are complementary experimental regimes rather than simultaneous classical attributes.</p>
<p>Modern quantum theory describes systems by state vectors/amplitudes. “Wave” and “particle” are effective models for different phenomena. The double-slit experiment is a classic illustration: single detections are localized, but the accumulated distribution can show interference.</p>
""",
        "equations": [
            ("Double-slit intensity", '<div class="eq">I(θ) ∝ cos²(πd sinθ/λ) · sinc²(πa sinθ/λ)</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 300" role="img" aria-label="Double-slit interference pattern">
<rect x="60" y="60" width="20" height="180" fill="rgba(130,175,255,0.35)"/>
<line x1="80" y1="90" x2="560" y2="90" stroke="rgba(130,175,255,0.3)"/>
<line x1="80" y1="150" x2="560" y2="150" stroke="rgba(130,175,255,0.3)"/>
<line x1="80" y1="210" x2="560" y2="210" stroke="rgba(130,175,255,0.3)"/>
<path d="M100 150q40-120 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0" fill="none" stroke="#22d3ee" stroke-width="2"/>
<text x="320" y="270" fill="#9fb3d9" font-size="13" text-anchor="middle">Interference pattern builds from many detections</text>
</svg>
<div class="visual-caption"><strong>Wave–particle behavior</strong><span>Localized detections + statistical interference.</span></div>
</div>
""",
        "examples": [
            "Electron diffraction and double-slit experiments.",
            "Photon interference in optical experiments.",
            "Atomic matter-wave interferometry.",
        ],
        "applications": [
            "Electron microscopy and diffraction.",
            "Quantum optics and interferometry.",
            "Precision measurement and lithography.",
        ],
        "related": [
            ("Double-slit lesson", "learn-double-slit.html"),
            ("Measurement", "term-measurement.html"),
        ],
        "references": [
            "Griffiths, D. J. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press.",
        ],
    },
    {
        "slug": "measurement",
        "term": "Quantum Measurement",
        "pronunciation": "MEH-shur-munt",
        "definition": "A physical interaction that produces a classical outcome and updates the quantum state; probabilities follow the Born rule in the ideal case.",
        "detail": """
<p>Quantum measurement is not a single universal process. It involves a quantum system, a measuring device, and an environment. In the idealized framework, a measurement in a chosen basis has outcomes with probabilities given by the Born rule, and the state is updated to the corresponding post-measurement state (for projective measurements).</p>
<p>Real measurements are noisy, imperfect, and coupled to the environment. Decoherence and quantum measurement theory describe how records become classical and how interference is lost. The measurement problem — how to interpret the transition from quantum possibilities to definite outcomes — remains a subject of foundations research and philosophical debate.</p>
""",
        "equations": [
            ("Born rule", '<div class="eq">P(outcome) = |⟨φ|ψ⟩|²</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 280" role="img" aria-label="Measurement device producing an outcome">
<rect x="120" y="90" width="180" height="100" rx="14" fill="none" stroke="#4f8cff" stroke-width="2"/>
<text x="210" y="145" fill="#9fb3d9" font-size="14" text-anchor="middle">Detector</text>
<path d="M80 140h120M300 140h120" stroke="rgba(34,211,238,0.5)" stroke-width="2"/>
<circle cx="470" cy="140" r="28" fill="none" stroke="#22d3ee" stroke-width="2"/>
<text x="470" y="146" fill="#b9f5ff" font-size="14" text-anchor="middle">Outcome</text>
<text x="320" y="240" fill="#9fb3d9" font-size="13" text-anchor="middle">Interaction + record + state update (idealized)</text>
</svg>
<div class="visual-caption"><strong>Measurement</strong><span>An outcome is produced; the state is updated in the ideal model.</span></div>
</div>
""",
        "examples": [
            "Spin measurements in Stern–Gerlach experiments.",
            "Photon detection in quantum optics.",
            "Qubit readout in quantum hardware.",
        ],
        "applications": [
            "Quantum computing readout.",
            "Quantum sensing and metrology.",
            "Foundational tests and interpretation.",
        ],
        "related": [
            ("Superposition", "term-superposition.html"),
            ("Schrödinger's cat", "term-schrodinger-cat.html"),
            ("Decoherence", "term-decoherence.html"),
        ],
        "references": [
            "Nielsen, M. A., & Chuang, I. L. (2010). Quantum Computation and Quantum Information. Cambridge University Press.",
        ],
    },
    {
        "slug": "pauli",
        "term": "Pauli Exclusion Principle",
        "pronunciation": "POH-lee",
        "definition": "No two identical fermions can occupy the same quantum state simultaneously; the total fermionic wavefunction is antisymmetric under particle exchange.",
        "detail": """
<p>The Pauli exclusion principle is a consequence of the antisymmetry requirement for the wavefunction of identical fermions. Swapping two fermions changes the sign of the wavefunction; if they occupied the same quantum state, the wavefunction would vanish. This explains the structure of atomic shells, chemical bonding, and the degeneracy pressure in white dwarfs and neutron stars.</p>
<p>Bosons do not obey the exclusion principle; their wavefunction is symmetric. This distinction underlies the diversity of matter and the behavior of lasers, Bose–Einstein condensates, and quantum statistics.</p>
""",
        "equations": [
            ("Antisymmetry", '<div class="eq">ψ(... , i, ..., j, ...) = −ψ(... , j, ..., i, ...)</div>'),
            ("Fermionic state", '<div class="eq">No two identical fermions in the same quantum state</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 260" role="img" aria-label="Fermions in orbitals">
<circle cx="180" cy="130" r="70" fill="none" stroke="rgba(130,175,255,0.3)" stroke-dasharray="4 4"/>
<circle cx="180" cy="100" r="10" fill="#22d3ee"/>
<circle cx="180" cy="160" r="10" fill="#a855f7"/>
<text x="180" y="225" fill="#9fb3d9" font-size="13" text-anchor="middle">Different quantum states in a shell</text>
</svg>
<div class="visual-caption"><strong>Pauli exclusion</strong><span>Fermions stack into different states; bosons can share.</span></div>
</div>
""",
        "examples": [
            "Electron shell structure in atoms.",
            "Degeneracy pressure in white dwarfs.",
            "Fermionic quantum gases.",
        ],
        "applications": [
            "Chemistry and materials stability.",
            "Astrophysics of compact objects.",
            "Quantum simulation of fermionic systems.",
        ],
        "related": [
            ("Qubit", "term-qubit.html"),
            ("Quantum entanglement", "term-entanglement.html"),
        ],
        "references": [
            "Pauli, W. (1925). Über den Ausdruck der energetischen Vollständigkeit... (original exclusion principle paper; see standard history of quantum mechanics).",
        ],
    },
    {
        "slug": "decoherence",
        "term": "Quantum Decoherence",
        "pronunciation": "dee-koo-HER-ense",
        "definition": "The loss of quantum coherence and interference through entanglement with an environment.",
        "detail": """
<p>Decoherence occurs when a quantum system interacts with many environmental degrees of freedom. The system–environment state becomes entangled, and interference terms between system states are suppressed when the environment states become effectively orthogonal. This explains why macroscopic objects appear classical and why quantum coherence is fragile.</p>
<p>Decoherence does not by itself answer every question about measurement outcomes; it explains the disappearance of interference and the emergence of classical-looking records. Different interpretations still debate the deeper measurement story. Quantum technologies fight decoherence with isolation, error correction, and fast operations.</p>
""",
        "equations": [
            ("Coherence loss", '<div class="eq">Off-diagonal density-matrix terms decay over time</div>'),
        ],
        "visual": """
<div class="visual-frame">
<svg viewBox="0 0 640 280" role="img" aria-label="Decoherence through environment coupling">
<circle cx="180" cy="140" r="45" fill="none" stroke="#4f8cff" stroke-width="2"/>
<text x="180" y="145" fill="#9fb3d9" font-size="12" text-anchor="middle">System</text>
<circle cx="460" cy="140" r="70" fill="none" stroke="rgba(168,85,247,0.4)" stroke-width="2"/>
<text x="460" y="145" fill="#9fb3d9" font-size="12" text-anchor="middle">Environment</text>
<path d="M225 140h235" stroke="rgba(34,211,238,0.5)" stroke-width="2"/>
<text x="320" y="235" fill="#9fb3d9" font-size="13" text-anchor="middle">Entanglement suppresses interference</text>
</svg>
<div class="visual-caption"><strong>Decoherence</strong><span>Environment entanglement makes interference hard to observe.</span></div>
</div>
""",
        "examples": [
            "A qubit coupled to phonons or photons.",
            "Macroscopic objects interacting with air and light.",
            "Superconducting circuits in cryogenic environments.",
        ],
        "applications": [
            "Designing isolated qubits and error correction.",
            "Understanding classical emergence.",
            "Quantum metrology and sensing limits.",
        ],
        "related": [
            ("Schrödinger's cat", "term-schrodinger-cat.html"),
            ("Measurement", "term-measurement.html"),
            ("Entanglement", "term-entanglement.html"),
        ],
        "references": [
            "Zurek, W. H. (2003). Decoherence, einselection, and the quantum-to-classical transition. Reviews of Modern Physics, 75, 715–797.",
        ],
    },
]