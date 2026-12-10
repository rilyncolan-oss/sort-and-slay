
import streamlit as st
import matplotlib.pyplot as plt
import random
import time

st.set_page_config(
    page_title="Sort & Slay",
    page_icon="🎀",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #241A2D;
    color: #F7F1F5;
}
h1, h2, h3 {
    color: #F4DDE9 !important;
}
p, label {
    color: #E5D5E8;
}
div.stButton > button {
    background-color: #D982AD;
    color: #241A2D;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}
div.stButton > button:hover {
    background-color: #B9A4E8;
    color: #241A2D;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("🎀 sort & slay.")
st.markdown("### Your little algorithm playground")
st.write("Learning algorithms, one comparison at a time.")

# ---------- PROJECT MISSION ----------
st.markdown(
    """
    <div style="
        background: linear-gradient(110deg, rgba(217,130,173,0.18), rgba(185,164,232,0.14));
        border: 1px solid rgba(217,130,173,0.45);
        border-radius: 16px;
        padding: 18px 22px;
        margin: 12px 0 22px 0;
    ">
        <div style="color:#D982AD; font-size:0.78rem; font-weight:700; letter-spacing:2px;">
            THE IDEA BEHIND THE PROJECT
        </div>
        <div style="color:#F4DDE9; font-size:1.25rem; font-weight:650; margin:7px 0;">
            Code is for everyone. Representation matters.
        </div>
        <div style="color:#E5D5E8; font-size:0.98rem;">
            Sort &amp; Slay makes computer science easier to explore through
            interactive learning, while celebrating the women who helped shape
            computing history.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------- SIDEBAR ----------
st.sidebar.title("✨ Your Sorting Lab")

algorithms = {
    "Bubble Sort": "Compares neighbouring numbers and swaps them when they are in the wrong order.",
    "Selection Sort": "Finds the smallest remaining number and places it in the next correct position.",
    "Insertion Sort": "Takes each number and inserts it into its correct position among the numbers already sorted.",
    "Merge Sort": "Divides the list into smaller sections, sorts them, and merges them back together.",
    "Quick Sort": "Uses a pivot to divide numbers into smaller and larger groups, then sorts each group."
}

algorithm = st.sidebar.selectbox(
    "Choose your algorithm",
    list(algorithms.keys())
)

number_count = st.sidebar.slider(
    "Number of elements", 5, 30, 15
)

speed = st.sidebar.slider(
    "Animation speed", 1, 10, 5
)

# ---------- NUMBER GENERATION ----------
if "numbers" not in st.session_state:
    st.session_state.numbers = [
        random.randint(10, 100)
        for _ in range(number_count)
    ]

if len(st.session_state.numbers) != number_count:
    st.session_state.numbers = [
        random.randint(10, 100)
        for _ in range(number_count)
    ]

if st.sidebar.button("🎲 Generate New Numbers"):
    st.session_state.numbers = [
        random.randint(10, 100)
        for _ in range(number_count)
    ]

# ---------- DRAWING FUNCTION ----------

def create_chart(numbers):
    fig, ax = plt.subplots(figsize=(10, 4))

    colors = ["#B9A4E8" for _ in numbers]

    bars = ax.bar(
        range(len(numbers)),
        numbers,
        color=colors
    )

    ax.set_facecolor("#241A2D")
    fig.patch.set_facecolor("#241A2D")

    ax.tick_params(colors="#F4DDE9")
    ax.set_xlabel("Position", color="#F4DDE9")
    ax.set_ylabel("Number value", color="#F4DDE9")
    ax.grid(axis="y", alpha=0.15)

    ax.set_ylim(0, max(110, max(numbers) + 10))

    for spine in ax.spines.values():
        spine.set_color("#6F5878")

    fig.tight_layout()

    return fig, ax, bars


def update_chart(fig, ax, bars, numbers, active=None):
    active = active or []

    for i, (bar, value) in enumerate(zip(bars, numbers)):
        bar.set_height(value)

        if i in active:
            bar.set_color("#D982AD")
        else:
            bar.set_color("#B9A4E8")

    ax.set_ylim(0, max(110, max(numbers) + 10))

    fig.canvas.draw_idle()


# ---------- SORTING ALGORITHMS ----------

def bubble_sort(a):
    comparisons = 0
    moves = 0

    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            comparisons += 1

            yield a.copy(), [j, j + 1], comparisons, moves, (
                f"Comparing {a[j]} and {a[j+1]}."
            )

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                moves += 1

                yield a.copy(), [j, j + 1], comparisons, moves, (
                    "The numbers were in the wrong order, so we swapped them!"
                )

    yield a.copy(), [], comparisons, moves, "All numbers are sorted!"


def selection_sort(a):
    comparisons = 0
    moves = 0

    for i in range(len(a)):
        smallest = i

        for j in range(i + 1, len(a)):
            comparisons += 1

            yield a.copy(), [smallest, j], comparisons, moves, (
                f"Checking whether {a[j]} is smaller than {a[smallest]}."
            )

            if a[j] < a[smallest]:
                smallest = j

        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            moves += 1

            yield a.copy(), [i, smallest], comparisons, moves, (
                f"Placing {a[i]} into its correct position."
            )

    yield a.copy(), [], comparisons, moves, "All numbers are sorted!"


def insertion_sort(a):
    comparisons = 0
    moves = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            yield a.copy(), [j, j + 1], comparisons, moves, (
                f"Finding the correct position for {key}."
            )

            if a[j] > key:
                a[j + 1] = a[j]
                moves += 1
                j -= 1
            else:
                break

        a[j + 1] = key
        moves += 1

        yield a.copy(), [j + 1], comparisons, moves, (
            f"Inserted {key} into its correct position."
        )

    yield a.copy(), [], comparisons, moves, "All numbers are sorted!"


def merge_sort(a):
    comparisons = 0
    moves = 0

    def merge(left, right, start):
        nonlocal comparisons, moves

        i = j = 0
        merged = []

        while i < len(left) and j < len(right):
            comparisons += 1

            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        for k, value in enumerate(merged):
            a[start + k] = value
            moves += 1

            yield (
                a.copy(),
                [start + k],
                comparisons,
                moves,
                "Merging two sorted sections together."
            )

    def divide(start, end):
        if end - start <= 1:
            return

        middle = (start + end) // 2

        yield from divide(start, middle)
        yield from divide(middle, end)

        left = a[start:middle]
        right = a[middle:end]

        yield from merge(left, right, start)

    yield from divide(0, len(a))

    yield a.copy(), [], comparisons, moves, "All sections have been merged!"


def quick_sort(a):
    comparisons = 0
    moves = 0

    def partition(low, high):
        nonlocal comparisons, moves

        pivot = a[high]
        i = low - 1

        for j in range(low, high):
            comparisons += 1

            yield (
                a.copy(),
                [j, high],
                comparisons,
                moves,
                f"Comparing {a[j]} with pivot {pivot}."
            )

            if a[j] <= pivot:
                i += 1

                if i != j:
                    a[i], a[j] = a[j], a[i]
                    moves += 1

                    yield (
                        a.copy(),
                        [i, j],
                        comparisons,
                        moves,
                        "Moving a smaller number before the pivot."
                    )

        if i + 1 != high:
            a[i + 1], a[high] = a[high], a[i + 1]
            moves += 1

        yield (
            a.copy(),
            [i + 1],
            comparisons,
            moves,
            f"Pivot {pivot} is now in its correct position."
        )

        return i + 1

    def sort(low, high):
        if low < high:
            events = partition(low, high)
            pivot_index = None

            while True:
                try:
                    event = next(events)
                    yield event

                    if len(event[1]) == 1:
                        pivot_index = event[1][0]

                except StopIteration:
                    break

            if pivot_index is not None:
                yield from sort(low, pivot_index - 1)
                yield from sort(pivot_index + 1, high)

    yield from sort(0, len(a) - 1)

    yield a.copy(), [], comparisons, moves, "All numbers are sorted!"


# ---------- MAIN DISPLAY ----------
st.divider()

st.subheader("Your Algorithm Playground")

st.info(algorithms[algorithm])


# ---------- LEARNING CORNER ----------

learning_details = {
    "Bubble Sort": {
        "time": "Best: O(n²) | Average: O(n²) | Worst: O(n²)",
        "space": "O(1)",
        "stable": "Yes",
        "style": "In-place",
        "fact": "Bubble Sort repeatedly compares neighbouring values and swaps them when they are out of order."
    },
    "Selection Sort": {
        "time": "Best: O(n²) | Average: O(n²) | Worst: O(n²)",
        "space": "O(1)",
        "stable": "No",
        "style": "In-place",
        "fact": "Selection Sort finds the smallest value in the unsorted section and moves it into the next position."
    },
    "Insertion Sort": {
        "time": "Best: O(n) | Average: O(n²) | Worst: O(n²)",
        "space": "O(1)",
        "stable": "Yes",
        "style": "In-place",
        "fact": "Insertion Sort builds a sorted section one number at a time, inserting each new value where it belongs."
    },
    "Merge Sort": {
        "time": "Best: O(n log n) | Average: O(n log n) | Worst: O(n log n)",
        "space": "O(n)",
        "stable": "Yes",
        "style": "Not in-place",
        "fact": "Merge Sort divides the list into smaller sections, sorts them, and merges them back together."
    },
    "Quick Sort": {
        "time": "Best: O(n log n) | Average: O(n log n) | Worst: O(n²)",
        "space": "Average: O(log n) | Worst: O(n)",
        "stable": "No",
        "style": "In-place",
        "fact": "Quick Sort chooses a pivot and separates values into smaller and larger groups."
    }
}

with st.expander("💡 The Learning Corner", expanded=False):
    details = learning_details[algorithm]

    st.markdown(f"### ✨ {algorithm}")
    st.write(details["fact"])

    st.divider()

    st.markdown("**Time Complexity**")
    st.write(details["time"])

    info1, info2, info3 = st.columns(3)

    info1.metric("Space Complexity", details["space"])
    info2.metric("Stable?", details["stable"])
    info3.metric("Sorting Style", details["style"])

    st.caption(
        "Complexity describes how an algorithm's time or memory use "
        "changes as the number of elements increases."
    )

col1, col2, col3 = st.columns(3)

comparison_box = col1.empty()
moves_box = col2.empty()
elements_box = col3.empty()

comparison_box.metric("Comparisons", 0)
moves_box.metric("Moves", 0)
elements_box.metric("Elements", number_count)

chart_area = st.empty()
message = st.empty()

# Create the graph once
fig, ax, bars = create_chart(st.session_state.numbers)
chart_area.pyplot(fig, clear_figure=False)

# ---------- START SORTING ----------
if st.button("✨ Start Sorting"):

    numbers = st.session_state.numbers.copy()

    sort_functions = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }

    comparisons = 0
    moves = 0

    start_time = time.perf_counter()

    events = sort_functions[algorithm](numbers)

    for current, active, comparisons, moves, explanation in events:

        # Update the existing graph instead of rebuilding it
        update_chart(fig, ax, bars, current, active)
        chart_area.pyplot(fig, clear_figure=False)

        comparison_box.metric("Comparisons", comparisons)
        moves_box.metric("Moves", moves)

        message.info(explanation)

        time.sleep((11 - speed) / 20)

    elapsed = time.perf_counter() - start_time

    st.session_state.numbers = numbers

    update_chart(fig, ax, bars, numbers)
    chart_area.pyplot(fig, clear_figure=False)

    st.success(
        f"Sorted successfully! 🎀 "
        f"{comparisons} comparisons and {moves} moves."
    )

    st.metric("Completion time", f"{elapsed:.3f} seconds")

    plt.close(fig)

# ---------- WOMEN IN COMPUTING SPOTLIGHT ----------
st.markdown("### 💗 Women in Computing")
st.write(
    "Meet a few of the women whose work helped shape computer science, "
    "engineering, mathematics, and technology."
)

women_profiles = {
    "Ada Lovelace": {
        "years": "1815–1852",
        "headline": "An early vision of computer programming",
        "bio": (
            "Ada Lovelace wrote notes about Charles Babbage's proposed "
            "Analytical Engine. Her notes included a detailed algorithm "
            "intended to be carried out by the machine, which is why she "
            "is widely recognized as the first computer programmer."
        ),
        "impact": (
            "She imagined that computers could do more than calculations, "
            "including working with symbols and ideas."
        )
    },
    "Grace Hopper": {
        "years": "1906–1992",
        "headline": "Making programming languages more accessible",
        "bio": (
            "Grace Hopper was a computer scientist and U.S. Navy officer. "
            "She helped develop one of the first compiler tools, which "
            "translated instructions into a form computers could process, "
            "and helped advance more human-readable programming languages."
        ),
        "impact": (
            "Her work helped make programming more practical and accessible "
            "to a wider range of people."
        )
    },
    "Katherine Johnson": {
        "years": "1918–2020",
        "headline": "Mathematics that helped send astronauts into space",
        "bio": (
            "Katherine Johnson was a mathematician at NASA. She calculated "
            "and checked important flight paths and trajectories for early "
            "U.S. crewed space missions."
        ),
        "impact": (
            "Her careful mathematical work played an important role in the "
            "success of early human spaceflight."
        )
    },
    "Margaret Hamilton": {
        "years": "1936–2024",
        "headline": "Software engineering for the Apollo missions",
        "bio": (
            "Margaret Hamilton led the team responsible for developing "
            "onboard flight software for NASA's Apollo missions. Her work "
            "helped establish software engineering as an important field."
        ),
        "impact": (
            "Her work showed how essential reliable software is in "
            "high-stakes systems."
        )
    }
}

chosen_woman = st.selectbox(
    "Choose a computing pioneer to learn about",
    list(women_profiles.keys())
)
profile = women_profiles[chosen_woman]

with st.container(border=True):
    st.markdown(f"#### ✨ {chosen_woman}")
    st.caption(profile["years"])
    st.markdown(f"**{profile['headline']}**")
    st.write(profile["bio"])
    st.markdown("**Why her work matters**")
    st.write(profile["impact"])

st.caption(
    "Different people, different paths, one shared impact on the world of technology. 💗"
)


# ---------- ALGORITHM KNOWLEDGE CHECK ----------
st.markdown("### 🧠 The Algorithm Challenge")
st.write(
    "Put your new knowledge to the test. Pick a question, choose your answer, "
    "and see what you remember!"
)

quiz_questions = {
    "Which algorithm repeatedly compares neighbouring values?": {
        "options": [
            "Selection Sort",
            "Bubble Sort",
            "Merge Sort",
            "Quick Sort"
        ],
        "answer": "Bubble Sort",
        "explanation": (
            "Bubble Sort compares neighbouring values and swaps them "
            "when they are in the wrong order."
        )
    },
    "Which algorithm divides a list into smaller sections and then merges them?": {
        "options": [
            "Insertion Sort",
            "Quick Sort",
            "Merge Sort",
            "Selection Sort"
        ],
        "answer": "Merge Sort",
        "explanation": (
            "Merge Sort uses divide and conquer: it splits the list, "
            "sorts the smaller sections, and merges them together."
        )
    },
    "Which algorithm uses a pivot to partition values?": {
        "options": [
            "Quick Sort",
            "Bubble Sort",
            "Insertion Sort",
            "Selection Sort"
        ],
        "answer": "Quick Sort",
        "explanation": (
            "Quick Sort chooses a pivot and partitions the list into "
            "values on either side of that pivot."
        )
    },
    "Which algorithm builds a sorted section one value at a time?": {
        "options": [
            "Merge Sort",
            "Bubble Sort",
            "Insertion Sort",
            "Quick Sort"
        ],
        "answer": "Insertion Sort",
        "explanation": (
            "Insertion Sort takes each new value and inserts it into "
            "the correct position in the section already sorted."
        )
    }
}

question = st.selectbox(
    "Choose your challenge question",
    list(quiz_questions.keys())
)
selected_answer = st.radio(
    "Your answer",
    quiz_questions[question]["options"],
    key="sort_slay_quiz_answer"
)

if st.button("Check my answer 💗"):
    if selected_answer == quiz_questions[question]["answer"]:
        st.success("That's right! You got it. ✨")
    else:
        st.warning(
            f"Not quite! The correct answer is "
            f"{quiz_questions[question]['answer']}."
        )
    st.info(quiz_questions[question]["explanation"])


st.divider()
st.markdown("Made with 💗 and Python | Sort & Slay")
