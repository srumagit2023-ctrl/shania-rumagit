import streamlit as st

# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="Welcome 💙",
    page_icon="💙",
    layout="centered"
)

# =========================================================
# DARK BLUE THEME + ANIMATIONS
# =========================================================

st.markdown("""
<style>

/* =========================================================
   DARK BLUE ANIMATED BACKGROUND
   ========================================================= */

.stApp {
    background: linear-gradient(
        135deg,
        #06152f 0%,
        #0a2450 50%,
        #06152f 100%
    );
    background-size: 300% 300%;
    animation: blueBackground 12s ease infinite;
}

@keyframes blueBackground {
    0% {
        background-position: 0% 50%;
    }
    50% {
        background-position: 100% 50%;
    }
    100% {
        background-position: 0% 50%;
    }
}


/* =========================================================
   FLOATING PARTICLES
   ========================================================= */

.particle {
    position: fixed;
    width: 5px;
    height: 5px;
    background: rgba(120, 200, 255, 0.8);
    border-radius: 50%;
    pointer-events: none;
    z-index: 0;

    box-shadow:
        0 0 6px rgba(100, 190, 255, 0.8),
        0 0 15px rgba(70, 160, 255, 0.6);

    animation: floatParticle linear infinite;
}

@keyframes floatParticle {
    0% {
        transform: translateY(110vh) scale(0.3);
        opacity: 0;
    }

    10% {
        opacity: 1;
    }

    50% {
        transform: translateY(50vh) scale(1);
        opacity: 0.9;
    }

    90% {
        opacity: 0.7;
    }

    100% {
        transform: translateY(-10vh) scale(0.2);
        opacity: 0;
    }
}

.p1 {
    left: 5%;
    animation-duration: 8s;
}

.p2 {
    left: 15%;
    animation-duration: 11s;
    animation-delay: 2s;
}

.p3 {
    left: 25%;
    animation-duration: 9s;
    animation-delay: 4s;
}

.p4 {
    left: 35%;
    animation-duration: 13s;
    animation-delay: 1s;
}

.p5 {
    left: 45%;
    animation-duration: 10s;
    animation-delay: 3s;
}

.p6 {
    left: 55%;
    animation-duration: 12s;
    animation-delay: 5s;
}

.p7 {
    left: 65%;
    animation-duration: 9s;
    animation-delay: 2s;
}

.p8 {
    left: 75%;
    animation-duration: 14s;
    animation-delay: 4s;
}

.p9 {
    left: 85%;
    animation-duration: 10s;
    animation-delay: 1s;
}

.p10 {
    left: 95%;
    animation-duration: 12s;
    animation-delay: 6s;
}

.p11 {
    left: 10%;
    width: 3px;
    height: 3px;
    animation-duration: 15s;
    animation-delay: 6s;
}

.p12 {
    left: 30%;
    width: 4px;
    height: 4px;
    animation-duration: 17s;
    animation-delay: 8s;
}

.p13 {
    left: 50%;
    width: 3px;
    height: 3px;
    animation-duration: 14s;
    animation-delay: 7s;
}

.p14 {
    left: 70%;
    width: 4px;
    height: 4px;
    animation-duration: 16s;
    animation-delay: 5s;
}

.p15 {
    left: 90%;
    width: 3px;
    height: 3px;
    animation-duration: 13s;
    animation-delay: 9s;
}


/* =========================================================
   BUTTON ANIMATION
   ========================================================= */

.stButton > button {
    position: relative;
    overflow: hidden;

    transition:
        transform 0.15s ease,
        box-shadow 0.2s ease;

    box-shadow:
        0 0 0 rgba(80, 170, 255, 0);
}


/* =========================================================
   HOVER GLOW
   ========================================================= */

.stButton > button:hover {
    transform:
        translateY(-3px)
        scale(1.03);

    box-shadow:
        0 0 10px rgba(80, 170, 255, 0.5),
        0 0 25px rgba(80, 170, 255, 0.35),
        0 0 45px rgba(80, 170, 255, 0.2);
}


/* =========================================================
   MOVING SHINE
   ========================================================= */

.stButton > button::after {
    content: "";

    position: absolute;

    top: -100%;
    left: -120%;

    width: 60%;
    height: 300%;

    background: linear-gradient(
        90deg,
        transparent,
        rgba(255, 255, 255, 0.7),
        transparent
    );

    transform: rotate(25deg);

    pointer-events: none;
}

.stButton > button:hover::after {
    animation: buttonShine 0.8s ease;
}

@keyframes buttonShine {
    0% {
        left: -120%;
    }

    100% {
        left: 150%;
    }
}


/* =========================================================
   CLICK GLOW
   ========================================================= */

.stButton > button:active {
    transform: scale(0.94);

    box-shadow:
        0 0 15px rgba(120, 210, 255, 0.9),
        0 0 35px rgba(80, 170, 255, 0.7),
        0 0 60px rgba(80, 170, 255, 0.5);

    transition: 0.05s;
}


/* =========================================================
   CLICK PULSE
   ========================================================= */

.stButton > button:active::before {
    content: "";

    position: absolute;

    top: 50%;
    left: 50%;

    width: 10px;
    height: 10px;

    border-radius: 50%;

    background: rgba(255, 255, 255, 0.95);

    transform: translate(-50%, -50%);

    animation: clickPulse 0.5s ease-out;

    pointer-events: none;
}

@keyframes clickPulse {
    0% {
        width: 10px;
        height: 10px;
        opacity: 1;

        box-shadow:
            0 0 10px white;
    }

    50% {
        opacity: 0.7;
    }

    100% {
        width: 180px;
        height: 180px;
        opacity: 0;

        box-shadow:
            0 0 40px rgba(100, 200, 255, 0.8);
    }
}


/* =========================================================
   TITLES
   ========================================================= */

h1,
h2,
h3 {
    animation: fadeDown 0.8s ease-out;
}

@keyframes fadeDown {
    from {
        opacity: 0;
        transform: translateY(-15px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}


/* =========================================================
   METRIC ANIMATION
   ========================================================= */

[data-testid="stMetric"] {
    animation: popIn 0.5s ease-out;
}

@keyframes popIn {
    from {
        opacity: 0;
        transform: scale(0.94);
    }

    to {
        opacity: 1;
        transform: scale(1);
    }
}

hr {
    opacity: 0.3;
}

</style>


<!-- FLOATING PARTICLES -->

<div class="particle p1"></div>
<div class="particle p2"></div>
<div class="particle p3"></div>
<div class="particle p4"></div>
<div class="particle p5"></div>
<div class="particle p6"></div>
<div class="particle p7"></div>
<div class="particle p8"></div>
<div class="particle p9"></div>
<div class="particle p10"></div>
<div class="particle p11"></div>
<div class="particle p12"></div>
<div class="particle p13"></div>
<div class="particle p14"></div>
<div class="particle p15"></div>

""", unsafe_allow_html=True)


# =========================================================
# MY PROFILE 👤
# =========================================================

st.title("👤 My Profile")

st.write(
    "✨ Fill in the information below to create your personalized profile."
)

name = st.text_input(
    "😊 What is your name?",
    key="profile_name"
)

age = st.number_input(
    "🎂 How old are you?",
    min_value=1,
    max_value=100,
    step=1,
    key="profile_age"
)

school = st.text_input(
    "🏫 What school do you go to?",
    key="profile_school"
)

subject = st.text_input(
    "📚 What is your favorite subject?",
    key="profile_subject"
)

hobby = st.text_input(
    "🎵 What is your favorite hobby?",
    key="profile_hobby"
)

if st.button(
    "✨ Create My Profile",
    key="create_profile",
    use_container_width=True
):

    if name and school and subject and hobby:

        st.success(
            "🎉 Profile created successfully!"
        )

        st.header(
            f"👋 Hello! My name is {name}."
        )

        st.write(
            f"🎂 I am **{age} years old**."
        )

        st.write(
            f"🏫 I go to **{school}**."
        )

        st.write(
            f"📚 My favorite subject is **{subject}**."
        )

        st.write(
            f"🎵 I enjoy **{hobby}**."
        )

        st.divider()

        st.subheader(
            "💙 About Me"
        )

        st.info(
            f"{name} is {age} years old and goes to {school}. "
            f"They enjoy {hobby} and their favorite subject is {subject}!"
        )

    else:

        st.warning(
            "⚠️ Please fill in all the fields before creating your profile."
        )


# =========================================================
# CALCULATOR 🧮
# =========================================================

st.divider()

st.title("🧮 Calculator")

st.caption(
    "✨ Tap the buttons and watch your calculation come to life!"
)

if "calc_display" not in st.session_state:
    st.session_state.calc_display = "0"


def add_number(number):

    display = st.session_state.calc_display

    if display == "0" or display == "Error":
        st.session_state.calc_display = number
    else:
        st.session_state.calc_display += number


def add_operator(operator):

    display = st.session_state.calc_display

    if display == "Error":
        return

    if display == "0" and operator != "-":
        return

    if display[-1:] in "+-*/":

        st.session_state.calc_display = (
            display[:-1] + operator
        )

    else:

        st.session_state.calc_display += operator


def add_decimal():

    display = st.session_state.calc_display

    if display == "Error":

        st.session_state.calc_display = "0."
        return

    last_number = display

    for operator in "+-*/":

        if operator in last_number:
            last_number = last_number.split(operator)[-1]

    if "." not in last_number:

        st.session_state.calc_display += "."


def calculate():

    display = st.session_state.calc_display

    if display == "Error":
        return

    if display[-1:] in "+-*/":
        return

    try:

        answer = eval(
            display,
            {"__builtins__": None},
            {}
        )

        if isinstance(answer, float):

            if answer.is_integer():
                answer = int(answer)

            else:
                answer = round(answer, 10)

        st.session_state.calc_display = str(answer)

    except:

        st.session_state.calc_display = "Error"


def clear():

    st.session_state.calc_display = "0"


st.markdown(
    "### 💙 Ready to calculate? ✨"
)

st.text_input(
    "Display",
    value=st.session_state.calc_display,
    disabled=True
)


# Calculator row 1
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button(
        "7️",
        use_container_width=True,
        on_click=add_number,
        args=("7",),
        key="calculator_7"
    )

with c2:
    st.button(
        "8️",
        use_container_width=True,
        on_click=add_number,
        args=("8",),
        key="calculator_8"
    )

with c3:
    st.button(
        "9️",
        use_container_width=True,
        on_click=add_number,
        args=("9",),
        key="calculator_9"
    )

with c4:
    st.button(
        "➗",
        use_container_width=True,
        on_click=add_operator,
        args=("/",),
        key="calculator_divide"
    )


# Calculator row 2
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button(
        "4️",
        use_container_width=True,
        on_click=add_number,
        args=("4",),
        key="calculator_4"
    )

with c2:
    st.button(
        "5️",
        use_container_width=True,
        on_click=add_number,
        args=("5",),
        key="calculator_5"
    )

with c3:
    st.button(
        "6️",
        use_container_width=True,
        on_click=add_number,
        args=("6",),
        key="calculator_6"
    )

with c4:
    st.button(
        "✖️",
        use_container_width=True,
        on_click=add_operator,
        args=("*",),
        key="calculator_multiply"
    )


# Calculator row 3
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button(
        "1️",
        use_container_width=True,
        on_click=add_number,
        args=("1",),
        key="calculator_1"
    )

with c2:
    st.button(
        "2️",
        use_container_width=True,
        on_click=add_number,
        args=("2",),
        key="calculator_2"
    )

with c3:
    st.button(
        "3️",
        use_container_width=True,
        on_click=add_number,
        args=("3",),
        key="calculator_3"
    )

with c4:
    st.button(
        "➖",
        use_container_width=True,
        on_click=add_operator,
        args=("-",),
        key="calculator_minus"
    )


# Calculator row 4
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button(
        "0️",
        use_container_width=True,
        on_click=add_number,
        args=("0",),
        key="calculator_0"
    )

with c2:
    st.button(
        " .",
        use_container_width=True,
        on_click=add_decimal,
        key="calculator_decimal"
    )

with c3:
    st.button(
        "➕",
        use_container_width=True,
        on_click=add_operator,
        args=("+",),
        key="calculator_plus"
    )

with c4:
    st.button(
        "🟰",
        use_container_width=True,
        on_click=calculate,
        key="calculator_equals"
    )

st.button(
    "🗑️ CLEAR",
    use_container_width=True,
    on_click=clear,
    key="calculator_clear"
)


# =========================================================
# GRADE CALCULATOR 📊
# =========================================================

st.divider()

st.title("📊 Grade Calculator")

st.write(
    "✨ Enter your subjects and marks to calculate your grades, "
    "percentage, and GPA."
)


def get_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 85:
        return "A"
    elif percentage >= 80:
        return "B+"
    elif percentage >= 75:
        return "B"
    elif percentage >= 70:
        return "C+"
    elif percentage >= 65:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


def get_gpa(percentage):

    if percentage >= 90:
        return 4.0
    elif percentage >= 85:
        return 3.7
    elif percentage >= 80:
        return 3.3
    elif percentage >= 75:
        return 3.0
    elif percentage >= 70:
        return 2.7
    elif percentage >= 65:
        return 2.3
    elif percentage >= 60:
        return 2.0
    else:
        return 0.0


number_of_subjects = st.number_input(
    "📚 How many subjects do you have?",
    min_value=1,
    max_value=15,
    value=3,
    step=1,
    key="number_of_subjects"
)


with st.form("grade_calculator_form"):

    subjects = []

    for i in range(int(number_of_subjects)):

        st.subheader(
            f"📖 Subject {i + 1}"
        )

        col1, col2, col3 = st.columns(
            [2, 1, 1]
        )

        with col1:

            subject_name = st.text_input(
                "Subject Name",
                placeholder="e.g. Mathematics",
                key=f"grade_name_{i}"
            )

        with col2:

            marks = st.number_input(
                "Your Marks",
                min_value=0.0,
                value=0.0,
                step=1.0,
                key=f"grade_marks_{i}"
            )

        with col3:

            maximum = st.number_input(
                "Maximum",
                min_value=1.0,
                value=100.0,
                step=1.0,
                key=f"grade_max_{i}"
            )

        subjects.append({
            "name": subject_name,
            "marks": marks,
            "maximum": maximum
        })

    calculate_grades = st.form_submit_button(
        "✨ Calculate My Grades",
        use_container_width=True
    )


if calculate_grades:

    valid = True

    for subject in subjects:

        if not subject["name"].strip():

            st.error(
                "⚠️ Please enter a name for every subject."
            )

            valid = False
            break

        if subject["marks"] > subject["maximum"]:

            st.error(
                f"⚠️ {subject['name']}: Your marks cannot be "
                "higher than the maximum marks."
            )

            valid = False
            break

    if valid:

        total_marks = sum(
            subject["marks"]
            for subject in subjects
        )

        total_possible = sum(
            subject["maximum"]
            for subject in subjects
        )

        percentage = (
            total_marks / total_possible
        ) * 100

        overall_grade = get_grade(
            percentage
        )

        subject_gpas = []

        for subject in subjects:

            subject_percentage = (
                subject["marks"] /
                subject["maximum"]
            ) * 100

            subject_gpas.append(
                get_gpa(subject_percentage)
            )

        gpa = (
            sum(subject_gpas) /
            len(subject_gpas)
        )

        st.header(
            "🎉 Your Results"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "📝 Total Marks",
                f"{total_marks:g}/{total_possible:g}"
            )

        with col2:

            st.metric(
                "📈 Percentage",
                f"{percentage:.1f}%"
            )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "🎓 GPA",
                f"{gpa:.2f}/4.0"
            )

        with col2:

            st.metric(
                "🏆 Overall Grade",
                overall_grade
            )

        st.header(
            "📊 Overall Performance"
        )

        st.progress(
            min(percentage / 100, 1.0)
        )

        if percentage >= 90:

            st.success(
                "🌟 Excellent! Outstanding performance!"
            )

        elif percentage >= 80:

            st.success(
                "🎉 Great job! Keep it up!"
            )

        elif percentage >= 70:

            st.info(
                "👍 Good work! Keep improving!"
            )

        elif percentage >= 60:

            st.warning(
                "📚 Keep studying and practicing!"
            )

        else:

            st.error(
                "💪 Keep working hard. You can improve!"
            )

        st.header(
            "📚 Subject Results"
        )

        for subject in subjects:

            subject_percentage = (
                subject["marks"] /
                subject["maximum"]
            ) * 100

            subject_grade = get_grade(
                subject_percentage
            )

            st.subheader(
                f"📖 {subject['name']}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.write("**📝 Marks**")

                st.write(
                    f"{subject['marks']:g}/"
                    f"{subject['maximum']:g}"
                )

            with col2:

                st.write("**📈 Percentage**")

                st.write(
                    f"{subject_percentage:.1f}%"
                )

            with col3:

                st.write("**🏆 Grade**")

                st.write(
                    subject_grade
                )

            st.divider()


# =========================================================
# QUIZ MASTER 📝
# =========================================================

st.divider()

st.title("📝 Quiz Master")

st.write(
    "✨ Create your own multiple-choice quiz!"
)


# =========================================================
# QUIZ SESSION STATE
# =========================================================

if "quiz_page" not in st.session_state:
    st.session_state.quiz_page = "setup"

if "questions" not in st.session_state:
    st.session_state.questions = []

if "current" not in st.session_state:
    st.session_state.current = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "quiz_title" not in st.session_state:
    st.session_state.quiz_title = ""


# =========================================================
# QUIZ SETUP
# =========================================================

if st.session_state.quiz_page == "setup":

    # =====================================================
    # QUIZ TITLE
    # =====================================================

    quiz_title = st.text_input(
        "🏷️ Quiz Title",
        placeholder="Example: Biology Chapter 1 Quiz",
        key="quiz_title_input"
    )

    st.caption(
        "💡 Give your quiz a title so it appears when you start the quiz!"
    )

    # =====================================================
    # NUMBER OF QUESTIONS
    # =====================================================

    number = st.number_input(
        "🔢 How many questions?",
        min_value=1,
        max_value=20,
        value=5,
        step=1,
        key="quiz_number"
    )

    questions = []

    # =====================================================
    # QUESTIONS
    # =====================================================

    for i in range(int(number)):

        st.subheader(
            f"❓ Question {i + 1}"
        )

        question = st.text_input(
            "Question",
            key=f"question_{i}",
            placeholder="Example: What is the capital of France?"
        )

        col1, col2 = st.columns(2)

        with col1:

            option_a = st.text_input(
                "🅰️ Option A",
                key=f"option_a_{i}",
                placeholder="Paris"
            )

            option_c = st.text_input(
                "©️ Option C",
                key=f"option_c_{i}",
                placeholder="Rome"
            )

        with col2:

            option_b = st.text_input(
                "🅱️ Option B",
                key=f"option_b_{i}",
                placeholder="London"
            )

            option_d = st.text_input(
                "🆓 Option D",
                key=f"option_d_{i}",
                placeholder="Madrid"
            )

        correct = st.selectbox(
            "✅ Correct answer",
            ["A", "B", "C", "D"],
            key=f"correct_{i}"
        )

        questions.append({
            "question": question,
            "A": option_a,
            "B": option_b,
            "C": option_c,
            "D": option_d,
            "correct": correct
        })

    # =====================================================
    # START QUIZ
    # =====================================================

    if st.button(
        "🚀 START QUIZ",
        use_container_width=True,
        key="start_quiz"
    ):

        valid = True

        # Check title
        if not quiz_title.strip():

            st.error(
                "⚠️ Please enter a title for your quiz."
            )

            valid = False

        # Check questions
        for q in questions:

            if (
                q["question"].strip() == ""
                or q["A"].strip() == ""
                or q["B"].strip() == ""
                or q["C"].strip() == ""
                or q["D"].strip() == ""
            ):

                valid = False
                break

        if valid:

            # Save title
            st.session_state.quiz_title = (
                quiz_title.strip()
            )

            # Save questions
            st.session_state.questions = questions

            # Reset quiz
            st.session_state.current = 0
            st.session_state.score = 0
            st.session_state.submitted = False

            # Go to quiz
            st.session_state.quiz_page = "quiz"

            st.rerun()

        elif quiz_title.strip():

            st.error(
                "⚠️ Please fill in every question and every option."
            )


# =========================================================
# QUIZ PAGE
# =========================================================

elif st.session_state.quiz_page == "quiz":

    questions = st.session_state.questions

    current = st.session_state.current

    total = len(questions)


    # =====================================================
    # RESULTS
    # =====================================================

    if current >= total:

        st.header(
            f"📚 {st.session_state.quiz_title}"
        )

        st.subheader(
            "🎉 Quiz Complete!"
        )

        score = st.session_state.score

        percentage = (
            score / total
        ) * 100

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "🏆 Score",
                f"{score} / {total}"
            )

        with col2:

            st.metric(
                "📈 Percentage",
                f"{percentage:.1f}%"
            )

        st.progress(
            percentage / 100
        )

        if percentage >= 90:

            st.success(
                "🌟 Excellent! You're a Quiz Master!"
            )

        elif percentage >= 75:

            st.success(
                "🎉 Great job! Keep it up!"
            )

        elif percentage >= 50:

            st.info(
                "👍 Good effort! You can do even better!"
            )

        else:

            st.warning(
                "📚 Keep practicing! You'll improve!"
            )

        if st.button(
            "🔄 CREATE NEW QUIZ",
            use_container_width=True,
            key="new_quiz"
        ):

            st.session_state.quiz_page = "setup"

            st.session_state.questions = []

            st.session_state.current = 0

            st.session_state.score = 0

            st.session_state.submitted = False

            st.session_state.quiz_title = ""

            st.rerun()


    # =====================================================
    # CURRENT QUESTION
    # =====================================================

    else:

        q = questions[current]

        # =================================================
        # QUIZ TITLE
        # =================================================

        st.header(
            f"📚 {st.session_state.quiz_title}"
        )

        st.write(
            f"**❓ Question {current + 1} of {total}**"
        )

        st.progress(
            (current + 1) / total
        )

        st.divider()

        # =================================================
        # QUESTION
        # =================================================

        st.subheader(
            q["question"]
        )

        letters = [
            "A",
            "B",
            "C",
            "D"
        ]

        def answer_text(letter):

            return (
                f"{letter}     {q[letter]}"
            )

        selected = st.radio(
            "💭 Choose your answer:",
            letters,
            format_func=answer_text,
            key=f"answer_{current}",
            disabled=st.session_state.submitted
        )


        # =================================================
        # SUBMIT
        # =================================================

        if not st.session_state.submitted:

            if st.button(
                "✅ SUBMIT ANSWER",
                use_container_width=True,
                key=f"submit_{current}"
            ):

                if selected == q["correct"]:

                    st.session_state.score += 1

                st.session_state.submitted = True

                st.rerun()


        # =================================================
        # ANSWER FEEDBACK
        # =================================================

        else:

            if selected == q["correct"]:

                st.success(
                    "🎉 Correct! Great job!"
                )

            else:

                st.error(
                    f"❌ Wrong! The correct answer is "
                    f"**{q['correct']}**."
                )


            # =============================================
            # NEXT QUESTION
            # =============================================

            if current + 1 < total:

                if st.button(
                    "➡️ NEXT QUESTION",
                    use_container_width=True,
                    key=f"next_{current}"
                ):

                    st.session_state.current += 1

                    st.session_state.submitted = False

                    st.rerun()


            # =============================================
            # SEE RESULTS
            # =============================================

            else:

                if st.button(
                    "🏆 SEE RESULTS",
                    use_container_width=True,
                    key="see_results"
                ):

                    st.session_state.current += 1

                    st.rerun()


import streamlit as st
import random

# ==========================================
# GUESS THE NUMBER GAME
# ==========================================

st.title("🎯 Guess the Number")
st.write("Choose your settings and try to guess the secret number!")

# ==========================================
# SESSION STATE
# ==========================================

if "game_started" not in st.session_state:
    st.session_state.game_started = False

if "game_finished" not in st.session_state:
    st.session_state.game_finished = False

if "attempts_used" not in st.session_state:
    st.session_state.attempts_used = 0

if "secret_number" not in st.session_state:
    st.session_state.secret_number = None

if "max_attempts" not in st.session_state:
    st.session_state.max_attempts = 5

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

# ==========================================
# GAME SETTINGS
# ==========================================

if not st.session_state.game_started:

    st.subheader("⚙️ Game Settings")

    with st.form("game_settings"):

        difficulty = st.selectbox(
            "Choose Difficulty",
            [
                "Very Easy (1–10)",
                "Easy (1–50)",
                "Normal (1–100)",
                "Hard (1–500)"
            ]
        )

        attempts = st.number_input(
            "Number of Attempts",
            min_value=1,
            max_value=50,
            value=5,
            step=1
        )

        start_game = st.form_submit_button(
            "🚀 START GAME",
            use_container_width=True
        )

    if start_game:

        difficulty_ranges = {
            "Very Easy (1–10)": (1, 10),
            "Easy (1–50)": (1, 50),
            "Normal (1–100)": (1, 100),
            "Hard (1–500)": (1, 500)
        }

        minimum, maximum = difficulty_ranges[difficulty]

        st.session_state.secret_number = random.randint(
            minimum, maximum
        )

        st.session_state.minimum = minimum
        st.session_state.maximum = maximum
        st.session_state.max_attempts = int(attempts)
        st.session_state.attempts_used = 0
        st.session_state.feedback = ""
        st.session_state.game_started = True
        st.session_state.game_finished = False

        st.rerun()

# ==========================================
# GAME SCREEN
# ==========================================

if st.session_state.game_started:

    st.subheader("🎮 Game Started!")

    st.write(
        f"Guess a number between **{st.session_state.minimum} "
        f"and {st.session_state.maximum}**."
    )

    remaining = (
        st.session_state.max_attempts
        - st.session_state.attempts_used
    )

    st.metric(
        "Attempts Remaining",
        f"{remaining}/{st.session_state.max_attempts}"
    )

    st.progress(
        st.session_state.attempts_used
        / st.session_state.max_attempts
    )

    # ==========================================
    # GUESS INPUT
    # ==========================================

    if not st.session_state.game_finished:

        with st.form("guess_form"):

            guess = st.number_input(
                "Enter your guess:",
                min_value=st.session_state.minimum,
                max_value=st.session_state.maximum,
                step=1,
                value=st.session_state.minimum,
                key="guess_input"
            )

            submit_guess = st.form_submit_button(
                "✨ SUBMIT GUESS",
                use_container_width=True
            )

        if submit_guess:

            st.session_state.attempts_used += 1

            if guess == st.session_state.secret_number:

                st.session_state.feedback = (
                    "🎉 CORRECT! YOU WON!"
                )

                st.session_state.game_finished = True

                st.balloons()

            elif st.session_state.attempts_used >= st.session_state.max_attempts:

                st.session_state.feedback = (
                    f"😢 Game Over! The number was "
                    f"{st.session_state.secret_number}."
                )

                st.session_state.game_finished = True

            elif guess < st.session_state.secret_number:

                st.session_state.feedback = (
                    "📈 Too low! Try a higher number."
                )

            else:

                st.session_state.feedback = (
                    "📉 Too high! Try a lower number."
                )

            st.rerun()

    # ==========================================
    # FEEDBACK
    # ==========================================

    if st.session_state.feedback:

        st.info(st.session_state.feedback)

    # ==========================================
    # PLAY AGAIN
    # ==========================================

    if st.session_state.game_finished:

        if st.button(
            "🔄 PLAY AGAIN",
            use_container_width=True
        ):

            st.session_state.game_started = False
            st.session_state.game_finished = False
            st.session_state.attempts_used = 0
            st.session_state.secret_number = None
            st.session_state.feedback = ""

            st.rerun()

    else:

        if st.button(
            "❌ END GAME",
            use_container_width=True
        ):

            st.session_state.game_started = False
            st.session_state.game_finished = False
            st.session_state.attempts_used = 0
            st.session_state.secret_number = None
            st.session_state.feedback = ""

            st.rerun()
import streamlit as st
from datetime import date

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="My To-Do List",
    page_icon="📝",
    layout="centered"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #07152f, #102b50, #172f55);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: #ffffff;
    text-shadow: 0 0 15px #60a5fa;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #b9d7ff !important;
    margin-bottom: 30px;
}

.task-card {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(147,197,253,0.35);
    border-radius: 15px;
    padding: 15px;
    margin: 10px 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563eb, #60a5fa);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #60a5fa, #93c5fd);
    color: #07152f;
    box-shadow: 0 0 15px #60a5fa;
    transform: translateY(-2px);
}

div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #2563eb, #60a5fa);
    color: white;
    border-radius: 12px;
    font-weight: bold;
    border: none;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 15px;
    border: 1px solid rgba(147,197,253,0.3);
}

hr {
    border-color: #41658f;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE
# ==========================================

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "task_counter" not in st.session_state:
    st.session_state.task_counter = 0

# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📝 MY TO-DO LIST</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Plan your day. Focus on your goals. Make it happen! ✨</p>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# PROGRESS TRACKER
# ==========================================

total_tasks = len(st.session_state.tasks)

completed_tasks = sum(
    1 for task in st.session_state.tasks
    if task["completed"]
)

remaining_tasks = total_tasks - completed_tasks

progress = (
    completed_tasks / total_tasks
    if total_tasks > 0 else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("📋 Total Tasks", total_tasks)
col2.metric("✅ Completed", completed_tasks)
col3.metric("⏳ Remaining", remaining_tasks)

st.write("### 🌟 Your Daily Progress")

st.progress(progress)

st.caption(f"You have completed {int(progress * 100)}% of your tasks!")

st.divider()

# ==========================================
# ADD NEW TASK
# ==========================================

st.subheader("➕ Add a New Task")

with st.form("add_task_form", clear_on_submit=True):

    task_name = st.text_input(
        "What do you need to do?",
        placeholder="e.g. Finish my biology homework..."
    )

    task_description = st.text_area(
        "Description (optional)",
        placeholder="Add some details about your task..."
    )

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "📂 Category",
            [
                "📚 Study",
                "🏠 Personal",
                "💻 Project",
                "🎯 Goals",
                "⭐ Other"
            ]
        )

    with col2:
        priority = st.selectbox(
            "⚡ Priority",
            [
                "🔴 High",
                "🟡 Medium",
                "🟢 Low"
            ]
        )

    deadline = st.date_input(
        "📅 Deadline",
        value=date.today()
    )

    add_task = st.form_submit_button(
        "✨ ADD TASK",
        use_container_width=True
    )

    if add_task:

        if task_name.strip():

            st.session_state.task_counter += 1

            st.session_state.tasks.append({
                "id": st.session_state.task_counter,
                "name": task_name.strip(),
                "description": task_description.strip(),
                "category": category,
                "priority": priority,
                "deadline": deadline,
                "completed": False
            })

            st.success("🎉 Your task has been added!")

        else:
            st.warning("Please enter a task name.")

# ==========================================
# TASK FILTER
# ==========================================

st.divider()

st.subheader("📌 My Tasks")

filter_option = st.selectbox(
    "Filter your tasks",
    [
        "All Tasks",
        "Incomplete",
        "Completed"
    ]
)

sort_option = st.selectbox(
    "Sort by",
    [
        "Recently Added",
        "Deadline",
        "Priority"
    ]
)

# ==========================================
# SORT TASKS
# ==========================================

tasks = st.session_state.tasks.copy()

if sort_option == "Deadline":
    tasks.sort(key=lambda x: x["deadline"])

elif sort_option == "Priority":
    priority_order = {
        "🔴 High": 1,
        "🟡 Medium": 2,
        "🟢 Low": 3
    }

    tasks.sort(
        key=lambda x: priority_order[x["priority"]]
    )

else:
    tasks.reverse()

# ==========================================
# DISPLAY TASKS
# ==========================================

if filter_option == "Incomplete":
    tasks = [t for t in tasks if not t["completed"]]

elif filter_option == "Completed":
    tasks = [t for t in tasks if t["completed"]]

if not tasks:

    st.info("🌈 No tasks here yet. Add a new task above!")

else:

    for task in tasks:

        st.markdown('<div class="task-card">', unsafe_allow_html=True)

        col1, col2 = st.columns([5, 1])

        with col1:

            if task["completed"]:
                st.markdown(
                    f"### ~~{task['name']}~~"
                )
                st.caption("✅ Completed")

            else:
                st.markdown(f"### {task['name']}")

            if task["description"]:
                st.write(task["description"])

            st.caption(
                f"{task['category']}  |  "
                f"{task['priority']}  |  "
                f"📅 {task['deadline'].strftime('%d %b %Y')}"
            )

            if not task["completed"] and task["deadline"] < date.today():
                st.warning("⚠️ This task is overdue!")

        with col2:

            if not task["completed"]:

                if st.button(
                    "✅ Done",
                    key=f"done_{task['id']}"
                ):

                    for t in st.session_state.tasks:
                        if t["id"] == task["id"]:
                            t["completed"] = True

                    st.rerun()

            else:

                if st.button(
                    "↩️ Undo",
                    key=f"undo_{task['id']}"
                ):

                    for t in st.session_state.tasks:
                        if t["id"] == task["id"]:
                            t["completed"] = False

                    st.rerun()

            if st.button(
                "🗑️ Delete",
                key=f"delete_{task['id']}"
            ):

                st.session_state.tasks = [
                    t for t in st.session_state.tasks
                    if t["id"] != task["id"]
                ]

                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# CLEAR COMPLETED TASKS
# ==========================================

st.divider()

st.subheader("🧹 Clean Up")

if completed_tasks > 0:

    if st.button(
        "🗑️ CLEAR ALL COMPLETED TASKS",
        use_container_width=True
    ):

        st.session_state.tasks = [
            task for task in st.session_state.tasks
            if not task["completed"]
        ]

        st.success("Completed tasks cleared!")
        st.rerun()

else:
    st.caption("You don't have any completed tasks to clear yet.")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <h3>💙 Keep Going!</h3>
        <p style="color:#b9d7ff;">
            Every small step brings you closer to your goals.
        </p>
        <p>✨ Stay organized. Stay productive. ✨</p>
    </div>
    """,
    unsafe_allow_html=True
)


import streamlit as st
import pandas as pd
import csv
import io
from datetime import date

# =====================================================
# PAGE SETTINGS
# =====================================================

st.set_page_config(
    page_title="Student Money Manager",
    page_icon="💸",
    layout="centered"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #080d25,
        #111b3b,
        #1d2450
    );
    color: white;
}

h1, h2, h3, h4, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    color: #ffffff;
    text-shadow: 0 0 15px #a78bfa;
}

.subtitle {
    text-align: center;
    color: #c4b5fd !important;
    font-size: 16px;
    margin-bottom: 25px;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(167,139,250,0.3);
    padding: 15px;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.15);
}

div[data-testid="stMetricLabel"] {
    color: #c4b5fd !important;
}

div[data-testid="stMetricValue"] {
    color: white !important;
}

div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #a78bfa);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #a78bfa, #c4b5fd);
    color: #111827;
    box-shadow: 0 0 15px #a78bfa;
    transform: translateY(-2px);
}

div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #7c3aed, #a78bfa);
    color: white;
    border-radius: 12px;
    font-weight: bold;
    border: none;
}

div[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #059669, #34d399);
    color: white;
    border-radius: 12px;
    font-weight: bold;
    border: none;
}

div[data-baseweb="tab-list"] {
    gap: 5px;
}

button[data-baseweb="tab"] {
    color: #c4b5fd !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: white !important;
    border-bottom-color: #a78bfa !important;
}

hr {
    border-color: rgba(167,139,250,0.3);
}

.transaction-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(167,139,250,0.25);
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 10px;
}

.small-caption {
    color: #c4b5fd;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

if "transactions" not in st.session_state:
    st.session_state.transactions = []

if "transaction_counter" not in st.session_state:
    st.session_state.transaction_counter = 0

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def format_money(amount):
    return "Rp " + f"{amount:,.0f}".replace(",", ".")


def get_totals():
    transactions = st.session_state.transactions

    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "Income"
    )

    expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "Expense"
    )

    balance = income - expenses

    return income, expenses, balance


def get_dataframe():
    return pd.DataFrame(st.session_state.transactions)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<div class="main-title">💸 STUDENT MONEY MANAGER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Track your money. Manage your spending. Build better habits. ✨</p>',
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# NAVIGATION
# =====================================================

dashboard_tab, record_tab, history_tab, data_tab = st.tabs([
    "🏠 Money Dashboard",
    "➕ Record a Transaction",
    "📜 Transaction History",
    "📊 Your Data"
])

# =====================================================
# MONEY DASHBOARD
# =====================================================

with dashboard_tab:

    st.subheader("👋 Welcome to Your Money Dashboard!")

    st.write("Here is an overview of your money.")

    income, expenses, balance = get_totals()

    total_transactions = len(st.session_state.transactions)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Total Balance",
            format_money(balance)
        )

    with col2:
        st.metric(
            "📈 Total Income",
            format_money(income)
        )

    with col3:
        st.metric(
            "📉 Total Expenses",
            format_money(expenses)
        )

    st.divider()

    st.subheader("✨ Financial Overview")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 💵 Your Money")

        if income == 0 and expenses == 0:
            st.info("Start recording transactions to see your financial overview.")

        else:

            overview = pd.DataFrame({
                "Type": ["Income", "Expenses"],
                "Amount": [income, expenses]
            })

            st.bar_chart(
                overview,
                x="Type",
                y="Amount"
            )

    with col2:

        st.markdown("### 📌 Quick Statistics")

        st.metric(
            "🧾 Total Transactions",
            total_transactions
        )

        if income > 0:
            savings_rate = max(0, (balance / income) * 100)

            st.metric(
                "🌱 Remaining Income",
                f"{savings_rate:.1f}%"
            )

        else:
            st.metric(
                "🌱 Remaining Income",
                "0%"
            )

        if balance > 0:
            st.success("🎉 Your balance is positive. Keep it up!")

        elif balance < 0:
            st.warning("⚠️ Your expenses are higher than your income.")

        else:
            st.info("Your financial journey starts here!")

    st.divider()

    st.subheader("🕒 Recent Transactions")

    if st.session_state.transactions:

        recent = sorted(
            st.session_state.transactions,
            key=lambda x: (x["date"], x["id"]),
            reverse=True
        )[:5]

        for t in recent:

            symbol = "🟢 +" if t["type"] == "Income" else "🔴 -"

            st.markdown(
                f"""
                <div class="transaction-card">
                    <b>{t['category']} · {t['name']}</b>
                    <br>
                    <span class="small-caption">{t['date']}</span>
                    <br>
                    <b>{symbol} {format_money(t['amount'])}</b>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("No transactions yet. Add your first transaction!")

# =====================================================
# RECORD A TRANSACTION
# =====================================================

with record_tab:

    st.subheader("➕ Record a Transaction")

    st.write("Enter the details of your income or expenses.")

    with st.form("transaction_form", clear_on_submit=True):

        transaction_type = st.radio(
            "Transaction Type",
            ["Income", "Expense"],
            horizontal=True
        )

        transaction_name = st.text_input(
            "Transaction Name",
            placeholder="e.g. Lunch, Allowance, Books..."
        )

        amount = st.number_input(
            "Amount (IDR)",
            min_value=0,
            max_value=1000000000,
            value=0,
            step=1000
        )

        if transaction_type == "Income":

            category = st.selectbox(
                "Income Category",
                [
                    "Allowance",
                    "Gift",
                    "Part-time Work",
                    "Scholarship",
                    "Savings",
                    "Other Income"
                ]
            )

        else:

            category = st.selectbox(
                "Expense Category",
                [
                    "Food & Drinks",
                    "Transportation",
                    "School Supplies",
                    "Entertainment",
                    "Shopping",
                    "Subscriptions",
                    "Other Expenses"
                ]
            )

        transaction_date = st.date_input(
            "Transaction Date",
            value=date.today()
        )

        description = st.text_area(
            "Description (Optional)",
            placeholder="Write some details..."
        )

        submit_transaction = st.form_submit_button(
            "✨ SAVE TRANSACTION",
            use_container_width=True
        )

        if submit_transaction:

            if not transaction_name.strip():

                st.warning("Please enter a transaction name.")

            elif amount <= 0:

                st.warning("Please enter an amount greater than zero.")

            else:

                st.session_state.transaction_counter += 1

                new_transaction = {
                    "id": st.session_state.transaction_counter,
                    "date": transaction_date,
                    "type": transaction_type,
                    "name": transaction_name.strip(),
                    "category": category,
                    "amount": int(amount),
                    "description": description.strip()
                }

                st.session_state.transactions.append(
                    new_transaction
                )

                st.success("🎉 Transaction saved successfully!")

                st.balloons()

                st.rerun()

# =====================================================
# TRANSACTION HISTORY
# =====================================================

with history_tab:

    st.subheader("📜 Transaction History")

    st.write("All your recorded income and expenses.")

    if st.session_state.transactions:

        search = st.text_input(
            "🔎 Search Transactions",
            placeholder="Search by name or category..."
        )

        type_filter = st.selectbox(
            "Filter by Type",
            [
                "All",
                "Income",
                "Expense"
            ]
        )

        filtered = st.session_state.transactions.copy()

        if type_filter != "All":

            filtered = [
                t for t in filtered
                if t["type"] == type_filter
            ]

        if search.strip():

            filtered = [
                t for t in filtered
                if search.lower() in t["name"].lower()
                or search.lower() in t["category"].lower()
            ]

        filtered.sort(
            key=lambda x: (x["date"], x["id"]),
            reverse=True
        )

        st.write(f"**Showing {len(filtered)} transaction(s)**")

        for t in filtered:

            col1, col2 = st.columns([5, 1])

            with col1:

                if t["type"] == "Income":
                    color = "#34d399"
                    sign = "+"
                    icon = "🟢"
                else:
                    color = "#fb7185"
                    sign = "-"
                    icon = "🔴"

                st.markdown(
                    f"""
                    <div class="transaction-card">
                        <b>{icon} {t['name']}</b>
                        <br>
                        <span class="small-caption">
                            {t['category']} · {t['date']}
                        </span>
                        <br>
                        <span style="color:{color};font-weight:bold;">
                            {sign} {format_money(t['amount'])}
                        </span>
                        <br>
                        <span class="small-caption">
                            {t['description']}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col2:

                if st.button(
                    "🗑️ Delete",
                    key=f"delete_{t['id']}"
                ):

                    st.session_state.transactions = [
                        x for x in st.session_state.transactions
                        if x["id"] != t["id"]
                    ]

                    st.rerun()

    else:

        st.info("You haven't recorded any transactions yet.")

# =====================================================
# YOUR DATA
# =====================================================

with data_tab:

    st.subheader("📊 Your Financial Data")

    st.write("View your financial records and download your data.")

    income, expenses, balance = get_totals()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "📈 Total Income",
            format_money(income)
        )

    with col2:

        st.metric(
            "📉 Total Expenses",
            format_money(expenses)
        )

    st.metric(
        "💰 Current Balance",
        format_money(balance)
    )

    st.divider()

    st.subheader("📋 Complete Transaction Data")

    if st.session_state.transactions:

        df = get_dataframe()

        display_df = df.drop(columns=["id"]).copy()

        display_df["date"] = display_df["date"].astype(str)

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("📥 Download Your Transactions")

        st.write(
            "Download your financial records as a CSV file "
            "to keep or open in Excel."
        )

        csv_buffer = io.StringIO()

        df_export = df.drop(columns=["id"]).copy()

        df_export["date"] = df_export["date"].astype(str)

        df_export.to_csv(
            csv_buffer,
            index=False,
            quoting=csv.QUOTE_MINIMAL
        )

        st.download_button(
            label="📥 DOWNLOAD TRANSACTIONS CSV",
            data="\ufeff" + csv_buffer.getvalue(),
            file_name=f"my_transactions_{date.today()}.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("Your transaction data will appear here once you add transactions.")

        st.download_button(
            label="📥 DOWNLOAD EMPTY CSV TEMPLATE",
            data="date,type,name,category,amount,description\n",
            file_name="student_money_template.csv",
            mime="text/csv",
            use_container_width=True
        )

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:20px;">

    <h3>💜 Your Money, Your Future</h3>

    <p style="color:#c4b5fd;">
        Save wisely. Spend carefully. Achieve your goals.
    </p>

    <p style="color:#a78bfa;">
        ✨ STUDENT MONEY MANAGER ✨
    </p>

</div>
""", unsafe_allow_html=True)
