# Scientists and research seed entries.
# Research entries are real, peer-reviewed papers with DOIs.

SCIENTISTS = [
    {
        "slug": "planck",
        "name": "Max Planck",
        "dates": "1858–1947",
        "field": "Theoretical physics; quantum theory",
        "monogram": "MP",
        "quote": "Energy is not a continuous quantity but exists in discrete packages.",
        "lead": "Planck's work on blackbody radiation introduced the idea that energy is quantized, opening the quantum revolution.",
        "bio": """
<p>Max Planck was a German theoretical physicist whose work on the spectrum of blackbody radiation led him to propose in 1900 that energy is emitted and absorbed in discrete units called quanta. The relation E = hν linked energy to frequency, with h now called Planck's constant. This was a radical break with classical continuity and a founding moment of quantum theory.</p>
<p>Planck was a rigorous and internationally recognized physicist; he later served in academic and scientific administration in Germany. His quantum hypothesis was initially met with caution, but it became central to physics.</p>
""",
        "contributions": [
            "Blackbody radiation and the quantum hypothesis (1900).",
            "The relation E = hν between energy and frequency.",
            "Foundational work on thermodynamics and physical law.",
        ],
        "equations": [
            ("Planck relation", '<div class="eq">E = hν</div>'),
            ("Blackbody spectrum", '<div class="eq">B(ν, T) ∝ ν³ / (e^(hν/kT) − 1)</div>'),
        ],
        "experiments": [
            "Precise measurements and theoretical analysis of blackbody radiation.",
            "International scientific collaboration and academic leadership.",
        ],
        "significance": "Planck's quantum hypothesis replaced continuous energy exchange with discrete quanta, launching quantum theory.",
        "timeline": [
            ("1858", "Born in Kiel, Germany."),
            ("1900", "Introduces the quantum hypothesis for blackbody radiation."),
            ("1918", "Nobel Prize in Physics."),
            ("1947", "Dies in Göttingen, Germany."),
        ],
        "related": [
            ("Quantum hypothesis / photons", "term-wave-particle.html"),
            ("Einstein", "scientist-einstein.html"),
            ("Blackbody and quantum theory", "learn-superposition.html"),
        ],
        "references": [
            "Planck, M. (1901). Uber das Gesetz der Energieverteilung im Normalspektrum. Annalen der Physik, 4, 553–563.",
        ],
    },
    {
        "slug": "einstein",
        "name": "Albert Einstein",
        "dates": "1879–1955",
        "field": "Theoretical physics; relativity and quantum theory",
        "monogram": "AE",
        "quote": "The important thing is not to stop questioning.",
        "lead": "Einstein explained the photoelectric effect with light quanta, developed relativity, and later posed entanglement challenges with Bohr.",
        "bio": """
<p>Albert Einstein was a German-born theoretical physicist whose 1905 papers transformed physics: the photoelectric effect, Brownian motion, special relativity, and mass–energy equivalence. His explanation of the photoelectric effect using light quanta (photons) was pivotal for quantum theory, though Einstein remained uneasy with some interpretations of quantum mechanics.</p>
<p>Einstein collaborated and debated with Niels Bohr, especially on entanglement and the completeness of quantum theory. The Einstein–Podolsky–Rosen (EPR) paper (1935) framed the tension between locality, realism, and quantum entanglement. He received the 1921 Nobel Prize in Physics for his work on the photoelectric effect.</p>
""",
        "contributions": [
            "Photoelectric effect and light quanta (1905).",
            "Special and general relativity.",
            "EPR paper and foundational debates on entanglement.",
        ],
        "equations": [
            ("Photoelectric equation", '<div class="eq">E_k = hf − φ</div>'),
            ("Mass–energy equivalence", '<div class="eq">E = mc²</div>'),
        ],
        "experiments": [
            "Theoretical explanation of the photoelectric effect.",
            "Annual reviews and correspondence that shaped the Bohr–Einstein debates.",
        ],
        "significance": "Einstein's light quanta helped establish the photon, while relativity reshaped space, time, and gravity.",
        "timeline": [
            ("1879", "Born in Ulm, Germany."),
            ("1905", "Annus mirabilis papers, including the photoelectric effect and special relativity."),
            ("1915", "General relativity."),
            ("1921", "Nobel Prize in Physics (awarded 1922)."),
            ("1955", "Dies in Princeton, USA."),
        ],
        "related": [
            ("Photoelectric effect / photons", "term-wave-particle.html"),
            ("Bohr", "scientist-bohr.html"),
            ("Entanglement", "term-entanglement.html"),
        ],
        "references": [
            "Einstein, A. (1905). Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt. Annalen der Physik, 17, 132–148.",
        ],
    },
    {
        "slug": "bohr",
        "name": "Niels Bohr",
        "dates": "1885–1962",
        "field": "Atomic physics; quantum foundations",
        "monogram": "NB",
        "quote": "An expert is a man who has made all the mistakes which can be made in a narrow field.",
        "lead": "Bohr's atomic model and complementarity shaped the old quantum theory and the Copenhagen interpretation.",
        "bio": """
<p>Niels Bohr was a Danish physicist who applied quantum ideas to the atom. His 1913 model proposed quantized electron orbits and successfully explained hydrogen's spectral lines. Bohr became a central figure in the Copenhagen group and a leading voice on complementarity and the interpretation of quantum mechanics.</p>
<p>Bohr's institute in Copenhagen became a hub for quantum physics. His debates with Einstein, especially on EPR and entanglement, helped clarify the strange correlations predicted by quantum theory.</p>
""",
        "contributions": [
            "Bohr atomic model (1913) and hydrogen spectra.",
            "Complementarity and Copenhagen-style interpretation.",
            "Leadership of the Copenhagen quantum physics community.",
        ],
        "equations": [
            ("Angular momentum quantization", '<div class="eq">L = nℏ, &nbsp; n = 1, 2, 3, …</div>'),
            ("Hydrogen levels", '<div class="eq">E_n = −(13.6 eV)/n²</div>'),
        ],
        "experiments": [
            "Explanation of hydrogen spectral lines.",
            "Theoretical work on atomic structure and complementarity.",
        ],
        "significance": "Bohr connected quantum theory to atoms and spectra and helped define the experimental/interpretational questions of quantum mechanics.",
        "timeline": [
            ("1885", "Born in Copenhagen, Denmark."),
            ("1913", "Papers on the atomic model and spectra."),
            ("1922", "Nobel Prize in Physics."),
            ("1962", "Dies in Copenhagen, Denmark."),
        ],
        "related": [
            ("Atomic model / spectra", "learn-superposition.html"),
            ("Einstein", "scientist-einstein.html"),
            ("Complementarity", "term-wave-particle.html"),
        ],
        "references": [
            "Bohr, N. (1913). On the constitution of atoms and molecules. Philosophical Magazine, 26, 1–25, 476–502.",
        ],
    },
    {
        "slug": "heisenberg",
        "name": "Werner Heisenberg",
        "dates": "1901–1976",
        "field": "Quantum mechanics; nuclear physics",
        "monogram": "WH",
        "quote": "What we observe is not nature itself, but nature exposed to our method of questioning.",
        "lead": "Heisenberg developed matrix mechanics and the uncertainty principle, shaping the formal core of quantum mechanics.",
        "bio": """
<p>Werner Heisenberg was a German physicist and a central architect of quantum mechanics. In 1925 he introduced matrix mechanics; with Pauli and Dirac, he helped establish the modern quantum framework. In 1927 he formulated the uncertainty principle, one of the most recognizable ideas in physics.</p>
<p>Heisenberg later worked on nuclear physics and was involved in the German nuclear energy program during World War II, a history that remains historically debated. He received the 1932 Nobel Prize in Physics for the creation of quantum mechanics.</p>
""",
        "contributions": [
            "Matrix mechanics (1925).",
            "Uncertainty principle (1927).",
            "Contributions to nuclear physics and quantum field theory.",
        ],
        "equations": [
            ("Uncertainty relation", '<div class="eq">Δx · Δp ≥ ħ/2</div>'),
            ("Matrix mechanics", '<div class="eq">(pq − qp) = iℏ</div>'),
        ],
        "experiments": [
            "Theoretical formulation of quantum mechanics and uncertainty.",
            "Nuclear physics research and post-war scientific work.",
        ],
        "significance": "Heisenberg's formalism and uncertainty principle are foundational to quantum mechanics and measurement theory.",
        "timeline": [
            ("1901", "Born in Würzburg, Germany."),
            ("1925", "Matrix mechanics."),
            ("1927", "Uncertainty principle; Nobel Prize in Physics."),
            ("1976", "Dies in Munich, Germany."),
        ],
        "related": [
            ("Uncertainty term", "term-uncertainty.html"),
            ("Quantum measurement", "term-measurement.html"),
            ("Schrödinger", "scientist-schrodinger.html"),
        ],
        "references": [
            "Heisenberg, W. (1927). Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik. Zeitschrift für Physik, 43, 172–198.",
        ],
    },
    {
        "slug": "schrodinger",
        "name": "Erwin Schrödinger",
        "dates": "1887–1961",
        "field": "Quantum mechanics; wave physics",
        "monogram": "ES",
        "quote": "The wavefunction is a mathematical abstraction, but it is a very successful one.",
        "lead": "Schrödinger's wave equation gave quantum mechanics a wave-based formulation; his cat thought experiment exposed the measurement problem.",
        "bio": """
<p>Erwin Schrödinger was an Austrian physicist who formulated the Schrödinger equation in 1926, providing a wave-based description of quantum systems. The equation is central to atomic, molecular, and condensed-matter physics. Schrödinger shared the 1933 Nobel Prize in Physics with Dirac for the discovery of new productive forms of atomic theory.</p>
<p>He also wrote widely on philosophy and physics. His 1935 cat paper was a thought experiment about the measurement problem, not a literal claim about cats.</p>
""",
        "contributions": [
            "Schrödinger equation (1926).",
            "Wave mechanics and quantum dynamics.",
            "Schrödinger's cat thought experiment (1935).",
        ],
        "equations": [
            ("Time-dependent Schrödinger equation", '<div class="eq">iℏ ∂ψ/∂t = Ĥψ</div>'),
            ("Time-independent form", '<div class="eq">Ĥψ = Eψ</div>'),
        ],
        "experiments": [
            "Theoretical formulation of wave mechanics.",
            "Thought experiments on measurement and superposition.",
        ],
        "significance": "The Schrödinger equation is one of the two foundational equations of quantum mechanics; the cat experiment remains a classic teaching tool for measurement.",
        "timeline": [
            ("1887", "Born in Vienna, Austria."),
            ("1926", "Schrödinger equation and wave mechanics."),
            ("1933", "Nobel Prize in Physics with Dirac."),
            ("1961", "Dies in Vienna, Austria."),
        ],
        "related": [
            ("Schrödinger's cat term", "term-schrodinger-cat.html"),
            ("Wave mechanics / equations", "learn-schrodinger-cat.html"),
            ("Heisenberg", "scientist-heisenberg.html"),
        ],
        "references": [
            "Schrödinger, E. (1926). An undulatory theory of the mechanics of atoms and molecules. Physical Review, 28, 104–112.",
        ],
    },
    {
        "slug": "feynman",
        "name": "Richard Feynman",
        "dates": "1918–1988",
        "field": "Quantum electrodynamics; physics education; quantum computing",
        "monogram": "RF",
        "quote": "Nature uses only the longest threads to weave her patterns, so each small piece of her fabric reveals the organization of the entire tapestry.",
        "lead": "Feynman transformed quantum electrodynamics with path integrals and diagrams, and later argued for simulating physics with quantum computers.",
        "bio": """
<p>Richard Feynman was an American theoretical physicist known for his work on quantum electrodynamics, path integrals, and Feynman diagrams. He shared the 1965 Nobel Prize in Physics with Schwinger and Tomonaga for quantum electrodynamics. Feynman was also a legendary educator and communicator.</p>
<p>In 1982, Feynman argued that quantum systems might be simulated efficiently by quantum computers, helping to motivate the field of quantum computing. His lectures and books remain influential.</p>
""",
        "contributions": [
            "Quantum electrodynamics and Feynman diagrams.",
            "Path integral formulation of quantum mechanics.",
            "Early argument for quantum simulation and quantum computing.",
        ],
        "equations": [
            ("Path integral", '<div class="eq">ψ(x,t) = ∫ 𝒜[e^(iS/ℏ)] ψ(x₀,t₀)</div>'),
            ("QED interaction", '<div class="eq">Light–matter interaction via exchange of photons</div>'),
        ],
        "experiments": [
            "Theoretical work on QED and path integrals.",
            "Physics education and public communication.",
        ],
        "significance": "Feynman's formulations and diagrams reshaped quantum field theory; his 1982 paper helped inspire quantum computing.",
        "timeline": [
            ("1918", "Born in New York City, USA."),
            ("1940s", "Work on quantum electrodynamics and the Manhattan Project."),
            ("1965", "Nobel Prize in Physics with Schwinger and Tomonaga."),
            ("1982", "Paper on simulating physics with computers."),
            ("1988", "Dies in Los Angeles, USA."),
        ],
        "related": [
            ("Quantum computing / qubits", "term-qubit.html"),
            ("Path integrals / quantum simulation", "learn-qubit.html"),
            ("Dirac", "scientist-dirac.html"),
        ],
        "references": [
            "Feynman, R. P. (1982). Simulating physics with computers. International Journal of Theoretical Physics, 21, 467–488.",
        ],
    },
    {
        "slug": "dirac",
        "name": "Paul Dirac",
        "dates": "1902–1984",
        "field": "Quantum mechanics; quantum field theory",
        "monogram": "PD",
        "quote": "Mathematics is the quality of the ideas, not the quantity.",
        "lead": "Dirac's relativistic equation predicted antimatter and helped shape quantum field theory.",
        "bio": """
<p>Paul Dirac was a British theoretical physicist who formulated the relativistic wave equation for the electron in 1928. The equation combined quantum mechanics with special relativity and naturally led to the prediction of antimatter (the positron). Dirac's work was foundational for quantum electrodynamics and quantum field theory.</p>
<p>He shared the 1933 Nobel Prize in Physics with Schrödinger. Dirac was known for precision and elegance in mathematical physics.</p>
""",
        "contributions": [
            "Relativistic electron equation (1928).",
            "Prediction of antimatter.",
            "Foundational work in quantum electrodynamics and bra–ket notation.",
        ],
        "equations": [
            ("Dirac equation", '<div class="eq">(iℏγ^μ ∂_μ − mc)ψ = 0</div>'),
            ("Antimatter prediction", '<div class="eq">Negative-energy solutions → positron</div>'),
        ],
        "experiments": [
            "Theoretical prediction of the positron.",
            "Quantum electrodynamics and mathematical foundations.",
        ],
        "significance": "The Dirac equation unified quantum mechanics with special relativity for spin-½ particles and predicted antimatter.",
        "timeline": [
            ("1902", "Born in Bristol, England."),
            ("1928", "Relativistic electron equation; antimatter prediction."),
            ("1933", "Nobel Prize in Physics with Schrödinger."),
            ("1984", "Dies in Tallahassee, USA."),
        ],
        "related": [
            ("Quantum field theory / antimatter", "term-qubit.html"),
            ("Feynman", "scientist-feynman.html"),
            ("Schrödinger", "scientist-schrodinger.html"),
        ],
        "references": [
            "Dirac, P. A. M. (1928). The quantum theory of the electron. Proceedings of the Royal Society A, 117, 610–624.",
        ],
    },
    {
        "slug": "bose",
        "name": "Satyendra Nath Bose",
        "dates": "1894–1974",
        "field": "Theoretical physics; quantum statistics",
        "monogram": "SN",
        "quote": "Science is the same everywhere.",
        "lead": "Bose developed quantum statistics for photons and bosons, later extended by Einstein to matter.",
        "bio": """
<p>Satyendra Nath Bose was an Indian physicist whose 1924 work on photon statistics provided a new way to count quantum states. Einstein extended the idea to massive particles, leading to Bose–Einstein statistics and, later, the prediction of Bose–Einstein condensation.</p>
<p>Bose contributed to theoretical physics and education in India, and his work became foundational for quantum statistics and many-body physics.</p>
""",
        "contributions": [
            "Bose statistics for photons (1924).",
            "Bose–Einstein statistics with Einstein.",
            "Contributions to theoretical physics and science education.",
        ],
        "equations": [
            ("Bose–Einstein distribution", '<div class="eq">⟨n⟩ = 1 / (e^(ε/kT) − 1)</div>'),
            ("Photon counting", '<div class="eq">Indistinguishable photons change state counting</div>'),
        ],
        "experiments": [
            "Theoretical work on quantum statistics.",
            "Later experimental realization of Bose–Einstein condensates.",
        ],
        "significance": "Bose's statistics distinguished bosons from fermions and opened the path to quantum many-body physics and BEC.",
        "timeline": [
            ("1894", "Born in Calcutta, India."),
            ("1924", "Bose statistics for photons."),
            ("1947", "Dies in Calcutta, India."),
        ],
        "related": [
            ("Wave–particle duality", "term-wave-particle.html"),
            ("Bose–Einstein statistics", "learn-superposition.html"),
            ("Einstein", "scientist-einstein.html"),
        ],
        "references": [
            "Bose, S. N. (1924). Plancks Gesetz und Lichtquantenhypothese. Zeitschrift für Physik, 26, 178–181.",
        ],
    },
    {
        "slug": "bell",
        "name": "John Bell",
        "dates": "1928–1990",
        "field": "Quantum foundations; particle physics",
        "monogram": "JB",
        "quote": "The universe is not only queerer than we suppose, but queerer than we can suppose.",
        "lead": "Bell's theorem showed that local hidden-variable theories cannot reproduce all quantum correlations, making entanglement experimentally testable.",
        "bio": """
<p>John Bell was a Northern Irish physicist whose 1964 theorem transformed the foundations of quantum mechanics. He showed that any local hidden-variable theory must satisfy certain inequalities, while quantum mechanics predicts violations. Bell's work made the entanglement debate an experimental question.</p>
<p>Bell also contributed to particle physics and the understanding of strong interactions. His theorem is now central to quantum information and foundational experiments.</p>
""",
        "contributions": [
            "Bell's theorem and Bell inequalities (1964).",
            "Foundations of quantum mechanics and entanglement.",
            "Contributions to particle physics.",
        ],
        "equations": [
            ("CHSH inequality", '<div class="eq">|S| ≤ 2 for local hidden variables</div>'),
            ("Quantum bound", '<div class="eq">|S| ≤ 2√2</div>'),
        ],
        "experiments": [
            "Theoretical theorem and inequalities.",
            "Experimental Bell tests by Clauser, Aspect, and others.",
        ],
        "significance": "Bell's theorem turned entanglement into an experimentally testable phenomenon and underpins quantum information.",
        "timeline": [
            ("1928", "Born in Belfast, Northern Ireland."),
            ("1964", "Bell's theorem and inequalities."),
            ("1990", "Dies in London, UK."),
        ],
        "related": [
            ("Entanglement term", "term-entanglement.html"),
            ("Bell test research", "research-aspect-1982.html"),
            ("CHSH / Bell inequality", "learn-uncertainty.html"),
        ],
        "references": [
            "Bell, J. S. (1964). On the Einstein Podolsky Rosen paradox. Physics Physics, 1, 195–200.",
        ],
    },
]

RESEARCH = [
    {
        "slug": "chhs-1969",
        "title": "Proposed Experiment to Test Local Hidden-Variable Theories",
        "short": "A blueprint for testing local realism with entangled particles.",
        "authors": "Clauser, J. H., Horne, A. A., Shimony, A., & Holt, R. A.",
        "date": "1969-10-15",
        "venue": "Physical Review Letters",
        "doi": "10.1103/PhysRevLett.23.880",
        "type": "Peer-reviewed article",
        "level": "Intermediate",
        "beginner": """
<p>This paper proposed a concrete experiment to test whether particles carry pre-determined “hidden” values that explain their correlations. The idea: measure entangled particles at different angles and compare the statistics. If local hidden variables were correct, the correlations would obey certain limits; quantum mechanics predicts stronger correlations. The proposal helped turn the Einstein–Podolsky–Rosen debate into an experimental program.</p>
""",
        "technical": """
<p>The authors outlined a Bell-type test using two particles and analyzer settings. They derived constraints that any local hidden-variable theory must satisfy. The CHSH inequality later provided a particularly clean formulation. The paper's significance is methodological: it specified measurable correlations and settings, making the foundational debate testable.</p>
""",
        "why": "It established the experimental logic for testing local realism and underpinned modern Bell tests and quantum information.",
        "applications": "Foundational for quantum cryptography, teleportation, and entanglement-based protocols.",
        "key_results": "Proposed a realizable Bell-test configuration and clarified the correlations needed to distinguish local hidden variables from quantum mechanics.",
        "references": [
            "Clauser, J. H., Horne, A. A., Shimony, A., & Holt, R. A. (1969). Proposed experiment to test local hidden-variable theories. Physical Review Letters, 23(15), 880–884.",
        ],
        "seed": True,
    },
    {
        "slug": "aspect-1982",
        "title": "Experimental Test of Bell's Inequalities Using Time-Varying Analyzers",
        "short": "A landmark experiment observed Bell inequality violations with entangled photons.",
        "authors": "Aspect, A., Dalibard, J., & Roger, G.",
        "date": "1982-12-30",
        "venue": "Physical Review Letters",
        "doi": "10.1103/PhysRevLett.49.1804",
        "type": "Peer-reviewed article",
        "level": "Intermediate–Advanced",
        "beginner": """
<p>This experiment used entangled photons and rapidly switching analyzers to test Bell inequalities. The results violated the inequality, supporting the quantum prediction and challenging local hidden-variable explanations. It was a major step in turning entanglement from a philosophical puzzle into a laboratory phenomenon.</p>
""",
        "technical": """
<p>The experiment measured correlation coefficients for analyzer settings and evaluated a Bell inequality. Time-varying analyzers helped close certain locality and setting-independence loopholes (though not every loophole was closed in this experiment). The observed correlations exceeded the classical bound. Later experiments addressed additional loopholes and precision.</p>
""",
        "why": "It provided strong experimental evidence for Bell inequality violation and demonstrated entanglement's nonclassical correlations.",
        "applications": "Entanglement-based quantum communication, cryptography, and foundational tests.",
        "key_results": "Observed Bell inequality violations with time-varying analyzers, supporting quantum mechanics over local hidden-variable models.",
        "references": [
            "Aspect, A., Dalibard, J., & Roger, G. (1982). Experimental test of Bell's inequalities using time-varying analyzers. Physical Review Letters, 49(25), 1804–1807.",
        ],
        "seed": True,
    },
    {
        "slug": "teleportation-1997",
        "title": "Experimental Quantum Teleportation",
        "short": "Teleported a quantum state using entanglement and classical communication.",
        "authors": "Bouwmeester, D., Pan, J.-W., Mattle, K., Eibl, M., Weinfurter, H., & Zeilinger, A.",
        "date": "1997-11-20",
        "venue": "Nature",
        "doi": "10.1038/37539",
        "type": "Peer-reviewed article",
        "level": "Intermediate–Advanced",
        "beginner": """
<p>Quantum teleportation transfers the state of a quantum system from one location to another using entanglement plus classical information. The experiment demonstrated this with photons: a joint measurement and a classical message allowed the receiver to reconstruct the state. It did not teleport matter or allow faster-than-light communication.</p>
""",
        "technical": """
<p>The protocol uses an entangled pair, a Bell-state measurement on the input and one half of the pair, and two classical bits to guide a unitary correction at the receiver. The experiment realized this for photonic polarization states. Teleportation is a primitive for quantum networks and repeaters.</p>
""",
        "why": "It demonstrated a core quantum communication primitive and showed entanglement's practical use for state transfer.",
        "applications": "Quantum repeaters, quantum networks, and quantum communication protocols.",
        "key_results": "Experimental teleportation of a photonic quantum state using entanglement and classical communication.",
        "references": [
            "Bouwmeester, D., Pan, J.-W., Mattle, K., Eibl, M., Weinfurter, H., & Zeilinger, A. (1997). Experimental quantum teleportation. Nature, 390(6660), 575–579.",
        ],
        "seed": True,
    },
    {
        "slug": "supremacy-2019",
        "title": "Quantum Supremacy Using a Programmable Superconducting Processor",
        "short": "A Google superconducting processor performed a sampling task beyond classical simulation claims.",
        "authors": "Arute, F., et al.",
        "date": "2019-10-23",
        "venue": "Nature",
        "doi": "10.1038/s41586-019-1678-0",
        "type": "Peer-reviewed article",
        "level": "Advanced",
        "beginner": """
<p>Google's Sycamore processor was used to run a random circuit sampling task. The authors reported that the task would take much longer on then-available classical computers. The result was widely discussed as “quantum supremacy,” though the claim depends on definitions and on improvements in classical simulation.</p>
""",
        "technical": """
<p>The experiment ran a sequence of single- and two-qubit gates on a superconducting processor and measured the output distribution. The analysis compared the observed sampling with classical simulation estimates. “Supremacy” here means a demonstrated computational advantage for a specific sampling task, not general-purpose speedup.</p>
""",
        "why": "It was a landmark demonstration of a large programmable quantum processor and sparked debate about practical quantum advantage.",
        "applications": "Quantum algorithm benchmarking, hardware characterization, and the search for useful quantum advantage.",
        "key_results": "Random circuit sampling on a 53-qubit superconducting processor, reported to be classically impractical within stated assumptions.",
        "references": [
            "Arute, F., Arya, K., Babbush, R., et al. (2019). Quantum supremacy using a programmable superconducting processor. Nature, 574(7779), 505–510.",
        ],
        "seed": True,
    },
    {
        "slug": "shor-1997",
        "title": "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer",
        "short": "Shor's algorithm showed a quantum computer could factor integers efficiently.",
        "authors": "Shor, P. W.",
        "date": "1997-11-01",
        "venue": "SIAM Journal on Computing",
        "doi": "10.1137/S0097539795293172",
        "type": "Peer-reviewed article",
        "level": "Advanced",
        "beginner": """
<p>Shor's algorithm uses quantum interference and the quantum Fourier transform to find the period of a function, which can be used to factor large integers and solve discrete logarithms. This threatened RSA-style public-key cryptography if large, fault-tolerant quantum computers become practical.</p>
""",
        "technical": """
<p>The algorithm reduces factoring to period finding, then uses quantum Fourier transform and number-theoretic reductions. The polynomial-time scaling is for the algorithmic model; practical execution requires many qubits and error correction. The result is theoretical and algorithmic, not a demonstration of factoring a large RSA number.</p>
""",
        "why": "It established a major quantum algorithm and motivated post-quantum cryptography and quantum hardware research.",
        "applications": "Cryptography (RSA/Discrete logs), quantum algorithms, and post-quantum cryptography.",
        "key_results": "A polynomial-time quantum algorithm for integer factorization and discrete logarithms.",
        "references": [
            "Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer. SIAM Journal on Computing, 26(5), 1484–1509.",
        ],
        "seed": True,
    },
    {
        "slug": "entanglement-review",
        "title": "Quantum Entanglement",
        "short": "A comprehensive review of entanglement theory, resources, and applications.",
        "authors": "Horodecki, R., Horodecki, P., Horodecki, M., & Horodecki, K.",
        "date": "2009-06-01",
        "venue": "Reviews of Modern Physics",
        "doi": "10.1103/RevModPhys.81.865",
        "type": "Peer-reviewed review",
        "level": "Advanced",
        "beginner": """
<p>This review explains quantum entanglement as a nonclassical form of correlation, how it is characterized, and why it matters for quantum information. It covers entanglement measures, Bell violations, teleportation, and connections to computation and communication.</p>
""",
        "technical": """
<p>The review surveys entanglement theory, including pure and mixed states, separability, entanglement witnesses, measures, and operational tasks. It discusses Bell inequalities and the resource theory of entanglement. The breadth makes it a common reference for students and researchers.</p>
""",
        "why": "It provides a broad, authoritative synthesis of entanglement concepts and applications.",
        "applications": "Quantum information, foundations, and communication.",
        "key_results": "Comprehensive review of entanglement theory, measures, and operational applications.",
        "references": [
            "Horodecki, R., Horodecki, P., Horodecki, M., & Horodecki, K. (2009). Quantum entanglement. Reviews of Modern Physics, 81(2), 865–942.",
        ],
        "seed": True,
    },
]