const QUESTIONS = [
  {
    key: "learning_style",
    question: "How do you best absorb new information?",
    subtitle: "Think about what helps things stick when you're learning something new.",
    type: "choice",
    options: [
      { value: "Visual",          label: "Visual",           icon: "👁️",  desc: "Charts, diagrams, colours" },
      { value: "Auditory",        label: "Auditory",         icon: "🎧",  desc: "Listening, discussing, podcasts" },
      { value: "Reading-Writing", label: "Reading / Writing",icon: "📖",  desc: "Notes, textbooks, writing summaries" },
      { value: "Kinesthetic",     label: "Hands-on",         icon: "🤲",  desc: "Practice, experiments, doing" },
    ],
  },
  {
    key: "attention_span_minutes",
    question: "How long can you focus before needing a break?",
    subtitle: "Be honest — this helps us match you to a realistic method.",
    type: "slider",
    min: 5, max: 60, step: 5, unit: "minutes", defaultValue: 25,
  },
  {
    key: "preferred_session_length",
    question: "What's your preferred study session length?",
    subtitle: "Not how long you should study — how long you actually like to.",
    type: "choice",
    options: [
      { value: "Short",  label: "Short",  icon: "⚡", desc: "Under 30 minutes" },
      { value: "Medium", label: "Medium", icon: "⏱️", desc: "30 – 60 minutes" },
      { value: "Long",   label: "Long",   icon: "🕐", desc: "Over 60 minutes" },
    ],
  },
  {
    key: "subject_type",
    question: "What subjects do you mainly study?",
    subtitle: "Pick the category that best describes your workload.",
    type: "choice",
    options: [
      { value: "STEM",       label: "STEM",       icon: "🔬", desc: "Maths, Science, Engineering, Tech" },
      { value: "Humanities", label: "Humanities", icon: "📜", desc: "History, Literature, Philosophy, Law" },
      { value: "Mixed",      label: "Mixed",      icon: "🎨", desc: "A bit of everything" },
    ],
  },
  {
    key: "self_discipline_score",
    question: "How would you rate your self-discipline when studying?",
    subtitle: "1 = easily distracted, 10 = laser focused.",
    type: "rating", min: 1, max: 10,
  },
  {
    key: "creativity_score",
    question: "How creative or imaginative are you?",
    subtitle: "1 = very logical / structured, 10 = very creative / free-thinking.",
    type: "rating", min: 1, max: 10,
  },
  {
    key: "memory_retention_score",
    question: "How well do you retain information after reading it once?",
    subtitle: "1 = I forget almost immediately, 10 = I remember most things easily.",
    type: "rating", min: 1, max: 10,
  },
  {
    key: "note_taking_habit",
    question: "How often do you take notes while studying?",
    subtitle: "Your current habit, not what you think you should do.",
    type: "choice",
    options: [
      { value: "Never",     label: "Never",     icon: "🚫", desc: "I just read or listen" },
      { value: "Sometimes", label: "Sometimes", icon: "✏️", desc: "When something seems important" },
      { value: "Always",    label: "Always",    icon: "📝", desc: "I write everything down" },
    ],
  },
  {
    key: "test_performance",
    question: "How would you describe your typical test performance?",
    subtitle: "Relative to your own expectations, not others.",
    type: "choice",
    options: [
      { value: "Poor",    label: "Below expectations", icon: "😟", desc: "I often underperform" },
      { value: "Average", label: "About average",      icon: "😐", desc: "I do okay" },
      { value: "Good",    label: "Above average",      icon: "😊", desc: "I usually do well" },
    ],
  },
  {
    key: "study_goal",
    question: "What is your primary study goal right now?",
    subtitle: "This shapes which method will serve you best.",
    type: "choice",
    options: [
      { value: "Exam prep",          label: "Exam prep",          icon: "🎯", desc: "I have tests coming up" },
      { value: "Deep understanding", label: "Deep understanding", icon: "🧠", desc: "I want to truly grasp the material" },
      { value: "Quick review",       label: "Quick review",       icon: "⚡", desc: "I need a fast refresher" },
    ],
  },
];
