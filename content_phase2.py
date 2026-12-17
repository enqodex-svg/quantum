# Phase 2 content: simulations, quizzes, learning paths, and the knowledge map.

SIMULATIONS = [
    {
        "slug": "doubleslit",
        "title": "Double-Slit Interference",
        "short": "Change wavelength, slit separation, and slit width to see how the fringe pattern changes.",
        "level": "Beginner–Intermediate",
        "formula": "I(θ) ∝ cos²(πd sinθ/λ) · sinc²(πa sinθ/λ)",
        "controls": [
            {"id": "lambda", "label": "Wavelength λ", "min": 400, "max": 700, "step": 10, "value": 550, "unit": "nm"},
            {"id": "separation", "label": "Slit separation d", "min": 10, "max": 100, "step": 1, "value": 40, "unit": "µm"},
            {"id": "width", "label": "Slit width a", "min": 5, "max": 60, "step": 1, "value": 20, "unit": "µm"},
        ],
        "readouts": [
            {"id": "fringe", "label": "Fringe spacing", "value": "—"},
            {"id": "envelope", "label": "Envelope width", "value": "—"},
        ],
        "note": "Idealized 2D scalar model. The screen coordinate is mapped to an angle; the pattern is normalized for visualization.",
    },
    {
        "slug": "tunneling",
        "title": "Quantum Tunneling",
        "short": "Adjust the barrier, width, and energy to see how the transmission probability changes.",
        "level": "Intermediate",
        "formula": "T ≈ (16E(V−E)/V²) e^(−2κa), κ = √(2m(V−E))/ℏ",
        "controls": [
            {"id": "height", "label": "Barrier height V", "min": 1, "max": 5, "step": 0.1, "value": 2.0, "unit": "eV"},
            {"id": "width", "label": "Barrier width a", "min": 0.2, "max": 5.0, "step": 0.1, "value": 1.0, "unit": "nm"},
            {"id": "energy", "label": "Particle energy E", "min": 0.2, "max": 4.9, "step": 0.1, "value": 1.0, "unit": "eV"},
        ],
        "readouts": [
            {"id": "kappa", "label": "κ", "value": "—"},
            {"id": "transmission", "label": "T (approx.)", "value": "—"},
        ],
        "note": "Electron mass; approximate rectangular-barrier formula for E < V. The exact prefactor depends on boundary conditions. T can be extremely small.",
    },
    {
        "slug": "uncertainty",
        "title": "Uncertainty and Wavepackets",
        "short": "Widen or narrow a Gaussian wavepacket and observe the position/momentum spread trade-off.",
        "level": "Intermediate",
        "formula": "Δx · Δp ≥ ℏ/2 (spreads; Gaussian states minimize the product)",
        "controls": [
            {"id": "width", "label": "Wavepacket width σ", "min": 10, "max": 200, "step": 1, "value": 60, "unit": "arb."},
        ],
        "readouts": [
            {"id": "dx", "label": "Δx", "value": "—"},
            {"id": "dp", "label": "Δp", "value": "—"},
            {"id": "product", "label": "Δx·Δp", "value": "—"},
        ],
        "note": "Arbitrary normalized units. The product is held roughly constant by the wavepacket construction; this illustrates the trade-off, not a full numerical solution.",
    },
    {
        "slug": "qubit",
        "title": "Qubit on the Bloch Sphere",
        "short": "Move the state vector on the Bloch sphere and see the measurement probabilities.",
        "level": "Beginner–Intermediate",
        "formula": "|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ) sin(θ/2)|1⟩",
        "controls": [
            {"id": "theta", "label": "Polar angle θ", "min": 0, "max": 180, "step": 1, "value": 60, "unit": "°"},
            {"id": "phi", "label": "Azimuthal angle φ", "min": 0, "max": 360, "step": 1, "value": 90, "unit": "°"},
        ],
        "readouts": [
            {"id": "p0", "label": "P(0)", "value": "—"},
            {"id": "p1", "label": "P(1)", "value": "—"},
        ],
        "note": "Pure-state Bloch sphere. Global phase is not visible; relative phase affects the state vector and interference.",
    },
    {
        "slug": "entanglement",
        "title": "Entanglement and CHSH",
        "short": "Set analyzer angles and compute the CHSH parameter for an ideal Bell state.",
        "level": "Intermediate–Advanced",
        "formula": "S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′); |S| ≤ 2 classical, ≤ 2√2 quantum",
        "controls": [
            {"id": "ab", "label": "Angle a − b", "min": 0, "max": 180, "step": 1, "value": 0, "unit": "°"},
            {"id": "abp", "label": "Angle a − b′", "min": 0, "max": 180, "step": 1, "value": 45, "unit": "°"},
            {"id": "apb", "label": "Angle a′ − b", "min": 0, "max": 180, "step": 1, "value": 45, "unit": "°"},
            {"id": "apbp", "label": "Angle a′ − b′", "min": 0, "max": 180, "step": 1, "value": 90, "unit": "°"},
        ],
        "readouts": [
            {"id": "s", "label": "S", "value": "—"},
            {"id": "bound", "label": "Classical bound", "value": "2"},
        ],
        "note": "Ideal Bell state with correlation E = −cos(2Δ). Real experiments have imperfect detectors, visibility, and loopholes.",
    },
    {
        "slug": "cat",
        "title": "Schrödinger's Cat and Decoherence",
        "short": "Increase environment coupling to see interference visibility disappear.",
        "level": "Intermediate",
        "formula": "Visibility decreases as system–environment entanglement grows",
        "controls": [
            {"id": "coupling", "label": "Environment coupling", "min": 0, "max": 100, "step": 1, "value": 20, "unit": "%"},
        ],
        "readouts": [
            {"id": "visibility", "label": "Interference visibility", "value": "—"},
            {"id": "branches", "label": "Branch separation", "value": "—"},
        ],
        "note": "Conceptual visualization, not a quantitative master equation. Decoherence suppresses interference; it does not by itself settle every interpretation of measurement.",
    },
]

QUIZZES = [
    {
        "slug": "superposition",
        "title": "Superposition Quiz",
        "short": "Amplitudes, probabilities, and what a superposition is not.",
        "level": "Beginner",
        "questions": [
            {
                "prompt": "If |α|² = 0.75, what is P(1)?",
                "options": ["0.25", "0.75", "1.5", "0.5"],
                "answer": 0,
                "explanation": "Probabilities sum to 1, so |β|² = 1 − 0.75 = 0.25.",
            },
            {
                "prompt": "Which statement best describes a superposition?",
                "options": [
                    "A classical mixture of two states",
                    "A quantum state with amplitudes that can interfere",
                    "A particle that is literally in two places",
                    "A hidden definite state unknown to us",
                ],
                "answer": 1,
                "explanation": "A superposition is a quantum state with complex amplitudes and interference; it is not simply a classical mixture or a hidden definite value.",
            },
            {
                "prompt": "Why can a superposition be useful for a quantum algorithm?",
                "options": ["It lets the computer read all outcomes at once", "Amplitudes can interfere to cancel or enhance outcomes", "It removes the need for measurement", "It makes every problem faster"],
                "answer": 1,
                "explanation": "Quantum algorithms design interference before measurement; measurement still yields one outcome.",
            },
        ],
    },
    {
        "slug": "double-slit",
        "title": "Double-Slit Quiz",
        "short": "Interference, which-path information, and single-particle buildup.",
        "level": "Beginner–Intermediate",
        "questions": [
            {
                "prompt": "What happens to the interference pattern if which-path information is obtained?",
                "options": ["It becomes brighter", "It disappears in the ideal case", "It shifts by one fringe", "It turns into a single dot"],
                "answer": 1,
                "explanation": "Which-path information destroys coherence between the paths; the pattern approaches two single-slit envelopes.",
            },
            {
                "prompt": "Why can individual particles build a fringe pattern?",
                "options": ["Each particle splits into two", "The pattern is the statistical result of many probabilistic detections", "The detector creates the pattern", "The particles communicate"],
                "answer": 1,
                "explanation": "Single detections are localized; the accumulated distribution follows the quantum probability, including interference.",
            },
            {
                "prompt": "Does the double-slit experiment require a conscious observer?",
                "options": ["Yes", "No; which-path information and decoherence matter", "Only for electrons", "Only for photons"],
                "answer": 1,
                "explanation": "Consciousness is not required; any which-path record or environmental interaction can destroy interference.",
            },
        ],
    },
    {
        "slug": "tunneling",
        "title": "Tunneling Quiz",
        "short": "Barrier height, width, mass, and the approximate transmission formula.",
        "level": "Intermediate",
        "questions": [
            {
                "prompt": "Why does a thinner barrier increase tunneling?",
                "options": ["The exponential factor becomes larger", "The particle gains energy", "The barrier disappears", "The particle becomes lighter"],
                "answer": 0,
                "explanation": "T ∝ e^(−2κa); smaller a gives a larger transmission probability.",
            },
            {
                "prompt": "What happens to tunneling for a heavier particle, all else equal?",
                "options": ["It increases", "It decreases", "It is unchanged", "It becomes classical certainty"],
                "answer": 1,
                "explanation": "Mass enters κ = √(2m(V−E))/ℏ; larger mass increases κ and suppresses tunneling.",
            },
            {
                "prompt": "Which is a real device that uses tunneling?",
                "options": ["Scanning tunneling microscope", "Incandescent light bulb", "Hydroelectric dam", "Gas turbine"],
                "answer": 0,
                "explanation": "Scanning tunneling microscopy relies on electron tunneling across a vacuum gap.",
            },
        ],
    },
    {
        "slug": "qubit",
        "title": "Qubit Quiz",
        "short": "Qubit states, the Hadamard gate, and entanglement limits.",
        "level": "Beginner–Intermediate",
        "questions": [
            {
                "prompt": "What does H|0⟩ produce?",
                "options": ["|1⟩", "(|0⟩ + |1⟩)/√2", "|0⟩ − |1⟩", "A classical 50/50 coin"],
                "answer": 1,
                "explanation": "The Hadamard gate creates an equal superposition with a relative phase of 0.",
            },
            {
                "prompt": "Why is a qubit not simply two classical bits?",
                "options": ["It is always |0⟩ or |1⟩", "It has a quantum state with amplitudes and phases; measurement gives one bit", "It can store four classical values", "It has no measurement"],
                "answer": 1,
                "explanation": "A qubit is a two-level quantum state; pre-measurement structure includes phases, but measurement yields one outcome.",
            },
            {
                "prompt": "Can entanglement alone send a message faster than light?",
                "options": ["Yes", "No; no-signaling holds", "Only with photons", "Only with atoms"],
                "answer": 1,
                "explanation": "Entanglement correlations are real, but local results look random; classical communication is needed to compare them.",
            },
        ],
    },
]

PATHS = [
    {
        "slug": "beginner",
        "title": "Beginner Path",
        "subtitle": "Core ideas without heavy mathematics.",
        "lessons": ["superposition", "double-slit"],
        "outcome": "Understand superposition, interference, and measurement in plain language.",
    },
    {
        "slug": "intermediate",
        "title": "Intermediate Path",
        "subtitle": "Wavepackets, barriers, and qubits.",
        "lessons": ["double-slit", "uncertainty", "tunneling", "qubit"],
        "outcome": "Connect wave mechanics, uncertainty, tunneling, and qubit operations.",
    },
    {
        "slug": "advanced",
        "title": "Advanced Path",
        "subtitle": "Foundations, entanglement, and measurement.",
        "lessons": ["uncertainty", "schrodinger-cat", "qubit"],
        "outcome": "Explore measurement, decoherence, and the qubit/entanglement picture.",
    },
]

MAP_NODES = {
    "superposition": {
        "name": "Superposition",
        "kind": "Concept",
        "description": "A quantum state that is a combination of basis states, with complex amplitudes that can interfere.",
        "tone": "blue",
        "links": [
            {"label": "Lesson: Superposition", "url": "learn-superposition.html"},
            {"label": "Term: Superposition", "url": "term-superposition.html"},
            {"label": "Simulation: Qubit", "url": "sim-qubit.html"},
        ],
    },
    "doubleslit": {
        "name": "Double Slit",
        "kind": "Experiment",
        "description": "Single-particle detections build an interference pattern when the paths remain coherent.",
        "tone": "cyan",
        "links": [
            {"label": "Lesson: Double Slit", "url": "learn-double-slit.html"},
            {"label": "Simulation: Double Slit", "url": "sim-doubleslit.html"},
        ],
    },
    "measurement": {
        "name": "Measurement",
        "kind": "Process",
        "description": "A physical interaction produces an outcome and updates the state; the Born rule gives probabilities.",
        "tone": "violet",
        "links": [
            {"label": "Term: Measurement", "url": "term-measurement.html"},
            {"label": "Lesson: Schrödinger's Cat", "url": "learn-schrodinger-cat.html"},
        ],
    },
    "entanglement": {
        "name": "Entanglement",
        "kind": "Concept",
        "description": "Nonclassical correlations between quantum systems; Bell tests probe local hidden variables.",
        "tone": "violet",
        "links": [
            {"label": "Term: Entanglement", "url": "term-entanglement.html"},
            {"label": "Research: Aspect 1982", "url": "research-aspect-1982.html"},
        ],
    },
    "qubit": {
        "name": "Qubit",
        "kind": "Technology",
        "description": "A two-level quantum system; the basic unit of quantum information.",
        "tone": "blue",
        "links": [
            {"label": "Term: Qubit", "url": "term-qubit.html"},
            {"label": "Lesson: Qubit", "url": "learn-qubit.html"},
            {"label": "Simulation: Bloch Sphere", "url": "sim-qubit.html"},
        ],
    },
    "bell": {
        "name": "Bell Test",
        "kind": "Experiment",
        "description": "Tests whether local hidden variables can reproduce observed quantum correlations.",
        "tone": "amber",
        "links": [
            {"label": "Research: Aspect 1982", "url": "research-aspect-1982.html"},
            {"label": "Term: Entanglement", "url": "term-entanglement.html"},
        ],
    },
    "teleportation": {
        "name": "Teleportation",
        "kind": "Application",
        "description": "Transfers a quantum state using entanglement plus classical communication.",
        "tone": "green",
        "links": [
            {"label": "Research: Bouwmeester 1997", "url": "research-teleportation-1997.html"},
            {"label": "Term: Entanglement", "url": "term-entanglement.html"},
        ],
    },
    "decoherence": {
        "name": "Decoherence",
        "kind": "Process",
        "description": "Loss of coherence and interference through entanglement with an environment.",
        "tone": "amber",
        "links": [
            {"label": "Term: Decoherence", "url": "term-decoherence.html"},
            {"label": "Lesson: Schrödinger's Cat", "url": "learn-schrodinger-cat.html"},
        ],
    },
    "cat": {
        "name": "Schrödinger's Cat",
        "kind": "Thought Experiment",
        "description": "A conceptual device for exploring measurement and macroscopic superposition.",
        "tone": "rose",
        "links": [
            {"label": "Lesson: Schrödinger's Cat", "url": "learn-schrodinger-cat.html"},
            {"label": "Term: Schrödinger's Cat", "url": "term-schrodinger-cat.html"},
        ],
    },
    "uncertainty": {
        "name": "Uncertainty",
        "kind": "Principle",
        "description": "Spreads in non-commuting observables are bounded; ΔxΔp ≥ ℏ/2 for position and momentum.",
        "tone": "cyan",
        "links": [
            {"label": "Lesson: Uncertainty", "url": "learn-uncertainty.html"},
            {"label": "Term: Uncertainty", "url": "term-uncertainty.html"},
            {"label": "Simulation: Uncertainty", "url": "sim-uncertainty.html"},
        ],
    },
}

MAP_EDGES = [
    ("superposition", "doubleslit"),
    ("doubleslit", "measurement"),
    ("measurement", "decoherence"),
    ("superposition", "qubit"),
    ("qubit", "bell"),
    ("bell", "entanglement"),
    ("entanglement", "teleportation"),
    ("qubit", "teleportation"),
    ("superposition", "cat"),
    ("measurement", "cat"),
    ("uncertainty", "measurement"),
    ("cat", "decoherence"),
]