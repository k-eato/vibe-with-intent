"""
EXERCISE 1 — Precision Prompts

Copilot completions read your comment as the SPEC. Vague spec in,
vague code out. You're going to prove that to yourself.

Process:
  Step 1: For each variant: put your cursor at the end of the comment line,
          press Enter, then wait — press Tab to accept the suggestion.
          If it does not automatically make a suggestion,
          start typing a function definition and it should.
  Step 2: After all three, look at the three functions side by side.
  Step 3: Compare. Which handled punctuation? Case? Empty strings?
  Step 4: Partner check — read your favorite comment aloud. Have your partner
          predicts what Copilot will have missed. Were they right?

RULE: Don't edit the generated code yet. First just NOTICE how the
      quality of the spec changed the quality of the code.
"""

# ===== VARIANTS =====

# VARIANT A (vague):
# palindrome function

# VARIANT B (better):
# returns True if the given string is a palindrome, ignoring case

# VARIANT C (precise):
# returns True if the given string is a palindrome, ignoring case,
# spaces, and all punctuation; an empty string is a palindrome;
# a single character is a palindrome


# ===== TEST HARNESS — run this file to check any variant =====
# (After accepting a suggestion as function `is_palindrome`,
#  uncomment these tests and run: python prompt_precision.py)

# assert is_palindrome("Racecar") is True
# assert is_palindrome("A man, a plan, a canal: Panama!") is True
# assert is_palindrome("") is True
# assert is_palindrome("hello") is False
# print("All tests passed ✅")