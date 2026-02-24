import streamlit as st

st.set_page_config(page_title="DSA Pattern Visualizer", layout="wide")

patterns = {
    "Two Pointers": {
        "description": (
            "A two-pointer pattern uses two indexes into the same structure to make comparisons or "
            "decisions in linear time. The pointers can move toward each other, move together, or run "
            "at different speeds depending on the problem."
        ),
        "intuition": (
            "Instead of checking every pair with nested loops, keep two positions i and j. "
            "Compare values at those positions and move one or both pointers to shrink the search space."
        ),
        "complexity": {"time": "O(n)", "space": "O(1)"},
        "code": {
            "Python": """left, right = 0, len(nums) - 1\n\nwhile left < right:\n    curr = nums[left] + nums[right]\n\n    if curr == target:\n        return [left, right]\n    if curr < target:\n        left += 1\n    else:\n        right -= 1\n\nreturn [-1, -1]\n""",
            "JavaScript": """let left = 0;
let right = nums.length - 1;

while (left < right) {
  const curr = nums[left] + nums[right];

  if (curr === target) return [left, right];
  if (curr < target) left += 1;
  else right -= 1;
}

return [-1, -1];
""",
            "Java": """int left = 0, right = nums.length - 1;

while (left < right) {
    int curr = nums[left] + nums[right];

    if (curr == target) return new int[]{left, right};
    if (curr < target) left++;
    else right--;
}

return new int[]{-1, -1};
""",
            "Cpp": """int left = 0, right = nums.size() - 1;

while (left < right) {
    int curr = nums[left] + nums[right];

    if (curr == target) return {left, right};
    if (curr < target) left++;
    else right--;
}

return {-1, -1};
""",
        },
    },
    "Hash Maps And Sets": {
        "description": "Use hash tables for constant-time lookup, counting, deduplication, and membership checks.",
        "intuition": "Trade memory for speed by precomputing what you need in a dictionary/set.",
        "complexity": {"time": "O(n)", "space": "O(n)"},
        "code": {
            "Python": """seen = set()\nfor x in nums:\n    if target - x in seen:\n        return True\n    seen.add(x)\nreturn False\n""",
            "JavaScript": """const seen = new Set();
for (const x of nums) {
  if (seen.has(target - x)) return true;
  seen.add(x);
}
return false;
""",
            "Java": """Set<Integer> seen = new HashSet<>();
for (int x : nums) {
    if (seen.contains(target - x)) return true;
    seen.add(x);
}
return false;
""",
            "Cpp": """unordered_set<int> seen;
for (int x : nums) {
    if (seen.count(target - x)) return true;
    seen.insert(x);
}
return false;
""",
        },
    },
    "Linked Lists": {
        "description": "Linked list problems focus on pointer updates, node insertion/deletion, and traversal safety.",
        "intuition": "Use dummy nodes and careful pointer rewiring to avoid edge-case bugs.",
        "complexity": {"time": "O(n)", "space": "O(1)"},
        "code": {
            "Python": """dummy = ListNode(0, head)\nprev, curr = dummy, head\n\nwhile curr:\n    nxt = curr.next\n    curr.next = prev\n    prev = curr\n    curr = nxt\n\nreturn prev\n""",
            "JavaScript": """let prev = null;
let curr = head;

while (curr) {
  const nxt = curr.next;
  curr.next = prev;
  prev = curr;
  curr = nxt;
}

return prev;
""",
            "Java": """ListNode prev = null, curr = head;

while (curr != null) {
    ListNode nxt = curr.next;
    curr.next = prev;
    prev = curr;
    curr = nxt;
}

return prev;
""",
            "Cpp": """ListNode* prev = nullptr;
ListNode* curr = head;

while (curr) {
    ListNode* nxt = curr->next;
    curr->next = prev;
    prev = curr;
    curr = nxt;
}

return prev;
""",
        },
    },
    "Fast And Slow Pointers": {
        "description": "Use two pointers moving at different speeds to detect cycles or find middle points.",
        "intuition": "If a cycle exists, a fast pointer eventually catches a slow pointer.",
        "complexity": {"time": "O(n)", "space": "O(1)"},
        "code": {
            "Python": """slow = fast = head\n\nwhile fast and fast.next:\n    slow = slow.next\n    fast = fast.next.next\n    if slow == fast:\n        return True\n\nreturn False\n""",
            "JavaScript": """let slow = head;
let fast = head;

while (fast && fast.next) {
  slow = slow.next;
  fast = fast.next.next;
  if (slow === fast) return true;
}

return false;
""",
            "Java": """ListNode slow = head, fast = head;

while (fast != null && fast.next != null) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow == fast) return true;
}

return false;
""",
            "Cpp": """ListNode* slow = head;
ListNode* fast = head;

while (fast && fast->next) {
    slow = slow->next;
    fast = fast->next->next;
    if (slow == fast) return true;
}

return false;
""",
        },
    },
    "Sliding Windows": {
        "description": "Expand and shrink a contiguous range to maintain constraints while scanning once.",
        "intuition": "Window state is updated incrementally instead of recomputing each range.",
        "complexity": {"time": "O(n)", "space": "O(1)"},
        "code": {
            "Python": """left = 0\nwindow_sum = 0\n\nfor right, value in enumerate(nums):\n    window_sum += value\n    while window_sum > k:\n        window_sum -= nums[left]\n        left += 1\n""",
            "JavaScript": """let left = 0;
let windowSum = 0;

for (let right = 0; right < nums.length; right++) {
  windowSum += nums[right];
  while (windowSum > k) {
    windowSum -= nums[left];
    left += 1;
  }
}
""",
            "Java": """int left = 0;
int windowSum = 0;

for (int right = 0; right < nums.length; right++) {
    windowSum += nums[right];
    while (windowSum > k) {
        windowSum -= nums[left++];
    }
}
""",
            "Cpp": """int left = 0, windowSum = 0;

for (int right = 0; right < nums.size(); right++) {
    windowSum += nums[right];
    while (windowSum > k) {
        windowSum -= nums[left++];
    }
}
""",
        },
    },
    "Binary Search": {
        "description": "Search sorted spaces by halving the candidate range each step.",
        "intuition": "Every comparison eliminates half the search interval.",
        "complexity": {"time": "O(log n)", "space": "O(1)"},
        "code": {
            "Python": """left, right = 0, len(nums) - 1\n\nwhile left <= right:\n    mid = (left + right) // 2\n    if nums[mid] == target:\n        return mid\n    if nums[mid] < target:\n        left = mid + 1\n    else:\n        right = mid - 1\n\nreturn -1\n""",
            "JavaScript": """let left = 0;
let right = nums.length - 1;

while (left <= right) {
  const mid = Math.floor((left + right) / 2);
  if (nums[mid] === target) return mid;
  if (nums[mid] < target) left = mid + 1;
  else right = mid - 1;
}

return -1;
""",
            "Java": """int left = 0, right = nums.length - 1;

while (left <= right) {
    int mid = left + (right - left) / 2;
    if (nums[mid] == target) return mid;
    if (nums[mid] < target) left = mid + 1;
    else right = mid - 1;
}

return -1;
""",
            "Cpp": """int left = 0, right = nums.size() - 1;

while (left <= right) {
    int mid = left + (right - left) / 2;
    if (nums[mid] == target) return mid;
    if (nums[mid] < target) left = mid + 1;
    else right = mid - 1;
}

return -1;
""",
        },
    },
    "Stacks": {
        "description": "Use LIFO processing for matching, monotonic constraints, and expression evaluation.",
        "intuition": "The last relevant item is often the first one you need next.",
        "complexity": {"time": "O(n)", "space": "O(n)"},
        "code": {
            "Python": """stack = []\n\nfor ch in s:\n    if ch in '([{':\n        stack.append(ch)\n    else:\n        if not stack:\n            return False\n        stack.pop()\n\nreturn not stack\n""",
            "JavaScript": """const stack = [];

for (const ch of s) {
  if ("([{".includes(ch)) stack.push(ch);
  else {
    if (!stack.length) return false;
    stack.pop();
  }
}

return stack.length === 0;
""",
            "Java": """Stack<Character> stack = new Stack<>();

for (char ch : s.toCharArray()) {
    if ("([{".indexOf(ch) >= 0) stack.push(ch);
    else {
        if (stack.isEmpty()) return false;
        stack.pop();
    }
}

return stack.isEmpty();
""",
            "Cpp": """stack<char> st;

for (char ch : s) {
    if (ch == '(' || ch == '[' || ch == '{') st.push(ch);
    else {
        if (st.empty()) return false;
        st.pop();
    }
}

return st.empty();
""",
        },
    },
}

sections = list(patterns.keys())
chapter_labels = [f"{idx:02d}  {section}" for idx, section in enumerate(sections, start=1)]
label_to_section = dict(zip(chapter_labels, sections))

if "selected_section" not in st.session_state:
    st.session_state.selected_section = sections[0]

if "selected_label" not in st.session_state:
    st.session_state.selected_label = chapter_labels[0]

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap');

.stApp, [class*="css"] {
    font-family: "Manrope", sans-serif;
}

h1 {
    font-size: 3rem !important;
    line-height: 1.05 !important;
    letter-spacing: -0.02em !important;
    font-weight: 800 !important;
}

h2 {
    font-size: 2.1rem !important;
    line-height: 1.15 !important;
    letter-spacing: -0.01em !important;
    font-weight: 700 !important;
}

p, li {
    font-size: 1.2rem !important;
    line-height: 1.6 !important;
}

[data-testid="stSidebar"] h2 {
    font-size: 2rem !important;
}

[data-testid="stRadio"] label p {
    font-size: 1.05rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricLabel"] p {
    font-size: 1rem !important;
}

[data-testid="stMetricValue"] {
    font-size: 1.4rem !important;
    font-weight: 700 !important;
}
</style>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([1.1, 2.9], gap="large")

with left_col:
    st.markdown("## Coding Interview Patterns")

    selected_label = st.radio(
        "Select chapter",
        chapter_labels,
        index=chapter_labels.index(st.session_state.selected_label),
        key="selected_label",
        label_visibility="collapsed",
    )
    selected = label_to_section[selected_label]

with right_col:
    data = patterns[selected]
    st.title(f"Introduction to {selected}")
    st.subheader("Intuition")
    st.write(data["description"])
    st.write(data["intuition"])

    t1, t2, t3, t4 = st.tabs(["Python", "JavaScript", "Java", "Cpp"])
    with t1:
        st.code(data["code"]["Python"], language="python")
    with t2:
        st.code(data["code"]["JavaScript"], language="javascript")
    with t3:
        st.code(data["code"]["Java"], language="java")
    with t4:
        st.code(data["code"]["Cpp"], language="cpp")

    c1, c2 = st.columns(2)
    with c1:
        st.metric("Time Complexity", data["complexity"]["time"])
    with c2:
        st.metric("Space Complexity", data["complexity"]["space"])
