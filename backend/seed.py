from database import get_connection, create_tables

problems = [
    ("Contains Duplicate", "Arrays & Hashing", "Easy"),
    ("Valid Anagram", "Arrays & Hashing", "Easy"),
    ("Two Sum", "Arrays & Hashing", "Easy"),
    ("Group Anagrams", "Arrays & Hashing", "Medium"),
    ("Top K Frequent Elements", "Arrays & Hashing", "Medium"),
    ("Product of Array Except Self", "Arrays & Hashing", "Medium"),
    ("Valid Sudoku", "Arrays & Hashing", "Medium"),
    ("Encode and Decode Strings", "Arrays & Hashing", "Medium"),
    ("Longest Consecutive Sequence", "Arrays & Hashing", "Medium"),
    ("Valid Palindrome", "Two Pointers", "Easy"),
    ("3Sum", "Two Pointers", "Medium"),
    ("Container With Most Water", "Two Pointers", "Medium"),
    ("Best Time to Buy & Sell Stock", "Sliding Window", "Easy"),
    ("Longest Substring No Repeat", "Sliding Window", "Medium"),
    ("Longest Repeating Char Replace", "Sliding Window", "Medium"),
    ("Minimum Window Substring", "Sliding Window", "Hard"),
    ("Valid Parentheses", "Stack", "Easy"),
    ("Min Stack", "Stack", "Medium"),
    ("Evaluate Reverse Polish", "Stack", "Medium"),
    ("Generate Parentheses", "Stack", "Medium"),
    ("Daily Temperatures", "Stack", "Medium"),
    ("Largest Rectangle Histogram", "Stack", "Hard"),
    ("Find Min in Rotated Array", "Binary Search", "Medium"),
    ("Search in Rotated Array", "Binary Search", "Medium"),
    ("Reverse Linked List", "Linked List", "Easy"),
    ("Merge Two Sorted Lists", "Linked List", "Easy"),
    ("Linked List Cycle", "Linked List", "Easy"),
    ("Reorder List", "Linked List", "Medium"),
    ("Remove Nth From End", "Linked List", "Medium"),
    ("Merge K Sorted Lists", "Linked List", "Hard"),
    ("Invert Binary Tree", "Trees", "Easy"),
    ("Maximum Depth of Binary Tree", "Trees", "Easy"),
    ("Same Tree", "Trees", "Easy"),
    ("Subtree of Another Tree", "Trees", "Easy"),
    ("Diameter of Binary Tree", "Trees", "Easy"),
    ("Balanced Binary Tree", "Trees", "Easy"),
    ("Lowest Common Ancestor BST", "Trees", "Medium"),
    ("Binary Tree Level Order", "Trees", "Medium"),
    ("Binary Tree Right Side View", "Trees", "Medium"),
    ("Validate Binary Search Tree", "Trees", "Medium"),
    ("Kth Smallest in BST", "Trees", "Medium"),
    ("Construct Binary Tree", "Trees", "Medium"),
    ("Binary Tree Max Path Sum", "Trees", "Hard"),
    ("Serialize Deserialize Tree", "Trees", "Hard"),
    ("Kth Largest in Stream", "Heap", "Easy"),
    ("Find Median from Data Stream", "Heap", "Hard"),
    ("Subsets", "Backtracking", "Medium"),
    ("Combination Sum", "Backtracking", "Medium"),
    ("Permutations", "Backtracking", "Medium"),
    ("Subsets II", "Backtracking", "Medium"),
    ("Combination Sum II", "Backtracking", "Medium"),
    ("Number of Islands", "Graphs", "Medium"),
    ("Clone Graph", "Graphs", "Medium"),
    ("Max Area of Island", "Graphs", "Medium"),
    ("Pacific Atlantic Water Flow", "Graphs", "Medium"),
    ("Course Schedule", "Graphs", "Medium"),
    ("Course Schedule II", "Graphs", "Medium"),
    ("Number of Connected Components", "Graphs", "Medium"),
    ("Graph Valid Tree", "Graphs", "Medium"),
    ("Climbing Stairs", "Dynamic Programming", "Easy"),
    ("House Robber", "Dynamic Programming", "Medium"),
    ("House Robber II", "Dynamic Programming", "Medium"),
    ("Longest Palindromic Substring", "Dynamic Programming", "Medium"),
    ("Coin Change", "Dynamic Programming", "Medium"),
    ("Maximum Product Subarray", "Dynamic Programming", "Medium"),
    ("Word Break", "Dynamic Programming", "Medium"),
    ("Longest Increasing Subsequence", "Dynamic Programming", "Medium"),
    ("Partition Equal Subset Sum", "Dynamic Programming", "Medium"),
    ("Unique Paths", "Dynamic Programming", "Medium"),
    ("Longest Common Subsequence", "Dynamic Programming", "Medium"),
    ("Insert Interval", "Intervals", "Medium"),
    ("Merge Intervals", "Intervals", "Medium"),
    ("Non-overlapping Intervals", "Intervals", "Medium"),
    ("Meeting Rooms", "Intervals", "Easy"),
    ("Meeting Rooms II", "Intervals", "Medium"),
    ("Rotate Image", "Math & Geometry", "Medium"),
    ("Spiral Matrix", "Math & Geometry", "Medium"),
    ("Set Matrix Zeroes", "Math & Geometry", "Medium"),
]


def seed():
    create_tables()
    conn = get_connection()
    cur = conn.cursor()

    for p in problems:
        cur.execute(
            """
            INSERT INTO problems (name, category, difficulty)
            VALUES (%s, %s, %s)
            ON CONFLICT DO NOTHING
            """,
            p,
        )

    conn.commit()
    cur.close()
    conn.close()
    print("Seeded successfully!")


if __name__ == "__main__":
    seed()