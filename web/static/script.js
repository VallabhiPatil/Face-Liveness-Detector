// List of Quantum Physics Questions and Options
const questions = [
    { 
      question: "What is the principle of superposition?", 
      options: ["A state can be in multiple states at once.", "A state can only be in one state.", "A particle exists only as a wave.", "A particle does not have a defined position."], 
      correct: 0 
    },
    { 
      question: "Who developed the quantum theory?", 
      options: ["Albert Einstein", "Niels Bohr", "Max Planck", "Isaac Newton"], 
      correct: 2 
    },
    { 
      question: "What is Schrödinger's cat?", 
      options: ["A thought experiment about quantum mechanics", "A theory about relativity", "A quantum particle", "A paradox in classical physics"], 
      correct: 0 
    },
    { 
      question: "What does Heisenberg's Uncertainty Principle state?", 
      options: ["It is impossible to know both the position and velocity of a particle precisely.", "The position of a particle can be determined precisely.", "Particles do not behave as waves.", "Quantum entanglement allows instant communication."], 
      correct: 0 
    },
    { 
      question: "What is quantum entanglement?", 
      options: ["Particles are linked in such a way that the state of one particle can affect another, regardless of distance.", "Particles can only be linked when they are near each other.", "Entanglement occurs when particles are observed.", "A concept only used in classical physics."], 
      correct: 0 
    },
    { 
      question: "What is a photon?", 
      options: ["A quantum of light", "A particle of matter", "A wave function", "A type of electron"], 
      correct: 0 
    },
    { 
      question: "What is the Planck constant?", 
      options: ["A constant used in calculating the energy of a photon.", "A measure of particle position.", "A constant used to determine the wavelength of light.", "A concept in classical mechanics."], 
      correct: 0 
    },
    { 
      question: "What is the main idea of the quantum mechanical model?", 
      options: ["Electrons are particles moving in fixed orbits.", "Electrons exist in fixed energy levels.", "Electrons exhibit both wave-like and particle-like behavior.", "The atom is entirely empty space."], 
      correct: 2 
    },
    { 
      question: "What does the term 'wave-particle duality' refer to?", 
      options: ["The ability of particles to behave like waves and waves to behave like particles.", "The ability of light to be split into separate waves.", "The behavior of atoms in high-energy states.", "The theory that electrons cannot exist in multiple states."], 
      correct: 0 
    },
    { 
      question: "What is the double-slit experiment a demonstration of?", 
      options: ["Wave-particle duality", "Heisenberg's Uncertainty Principle", "Classical mechanics", "Quantum tunneling"], 
      correct: 0 
    },
    { 
      question: "What is quantum tunneling?", 
      options: ["A particle passing through a potential barrier that it classically should not be able to pass.", "A particle's inability to pass through a barrier.", "A phenomenon in which photons are absorbed by matter.", "A phenomenon that only occurs at the atomic level."], 
      correct: 0 
    },
    { 
      question: "What did Max Planck propose?", 
      options: ["Energy is quantized.", "Light travels faster than sound.", "Matter is made of indivisible particles.", "The universe is expanding."], 
      correct: 0 
    },
    { 
      question: "What is the Pauli Exclusion Principle?", 
      options: ["Two electrons cannot occupy the same quantum state simultaneously.", "Electrons can exist in multiple quantum states.", "Electrons are always moving at the speed of light.", "Particles can exist in more than one dimension."], 
      correct: 0 
    },
    { 
      question: "What is quantum decoherence?", 
      options: ["The loss of quantum coherence between particles.", "A form of entanglement.", "The ability to observe quantum states.", "A theory explaining particle mass."], 
      correct: 0 
    },
    { 
      question: "Who is known for the creation of quantum mechanics?", 
      options: ["Niels Bohr", "Max Planck", "Erwin Schrödinger", "All of the above"], 
      correct: 3 
    },
    { 
      question: "What is a quantum state?", 
      options: ["A set of all possible properties of a quantum system.", "The fixed position of a particle.", "A classical state of motion.", "The wave function of a particle."], 
      correct: 0 
    },
    { 
      question: "What is the main feature of a Bose-Einstein condensate?", 
      options: ["It is a state of matter at near absolute zero where particles behave as one.", "It is a state of matter in high-energy conditions.", "It is a quantum state with no defined position.", "It is a theory about quantum gravity."], 
      correct: 0 
    },
    { 
      question: "What does the quantum field theory describe?", 
      options: ["The quantum behavior of fields and particles.", "The movement of classical objects.", "The speed of light in different materials.", "The relationship between time and space."], 
      correct: 0 
    },
    { 
      question: "What happens when a quantum system is observed?", 
      options: ["The system's wave function collapses.", "The system becomes more uncertain.", "The system always becomes more predictable.", "The system ceases to exist."], 
      correct: 0 
    }
  ];
  
  let currentQuestionIndex = 0;
  
  // Select the elements in the DOM
  const questionContainer = document.getElementById('question-container');
  const optionsContainer = document.getElementById('options-container');
  const questionList = document.getElementById('questions-list');
  
  // Function to display a question
  function displayQuestion(index) {
    const question = questions[index];
    questionContainer.textContent = question.question;
    
    optionsContainer.innerHTML = '';
    question.options.forEach((option, i) => {
      const optionElem = document.createElement('div');
      optionElem.textContent = option;
      optionElem.classList.add('option');
      optionElem.addEventListener('click', () => selectOption(i));
      optionsContainer.appendChild(optionElem);
    });
  }
  
  // Function to handle question selection from the right panel
  function selectQuestion(index) {
    currentQuestionIndex = index;
    displayQuestion(currentQuestionIndex);
  }
  
  // Function to select an option
  function selectOption(optionIndex) {
    const correctOption = questions[currentQuestionIndex].correct;
    alert(optionIndex === correctOption ? "Correct!" : "Incorrect!");
  }
  
  // Populate the questions list
  questions.forEach((_, i) => {
    const li = document.createElement('li');
    li.textContent = `Q${i + 1}`;
    li.addEventListener('click', () => selectQuestion(i));
    questionList.appendChild(li);
  });
  
  // Initially display the first question
  displayQuestion(currentQuestionIndex);
  
  // Webcam functionality
  navigator.mediaDevices.getUserMedia({ video: true })
    .then((stream) => {
      const videoElement = document.getElementById('video');
      videoElement.srcObject = stream;
    })
    .catch((error) => {
      console.log("Error accessing webcam: ", error);
    });
  