"""
Quick test script to check predictions without opening the browser.
Run: .\venv\Scripts\python.exe test_predictions.py
"""
import sys
sys.path.insert(0, '.')

from model import predict_depression

TEST_CASES = [
    # (text, expected)
    ("i feel so empty and tired of pretending everything is fine", "Depressed"),
    ("cant sleep again, late night thoughts taking over",           "Depressed"),
    ("nothing feels exciting anymore, just existing not living",    "Depressed"),
    ("it hurts but i cant even explain why",                        "Depressed"),
    ("i pretend fine but actually i am not",                        "Depressed"),
    ("just wanna disappear, no calls no messages nothing",          "Depressed"),
    ("had an amazing day with friends, feeling so good",            "Not Depressed"),
    ("everything worked out fine, so grateful for life",            "Not Depressed"),
    ("excited for tomorrow, things are getting better",             "Not Depressed"),
    ("in such time anxious but everything worked out fine",         "Not Depressed"),
]

print("\n" + "="*65)
print("  DEPRESSION DETECTION — PREDICTION TEST REPORT")
print("="*65)

passed = 0
failed = 0

for text, expected in TEST_CASES:
    result, error = predict_depression(text, None)
    if error:
        print(f"  ERROR: {error}")
        continue

    prediction  = result['prediction']
    confidence  = result['confidence'] * 100
    text_score  = result['text_score'] * 100
    is_correct  = prediction == expected
    status      = "✅ PASS" if is_correct else "❌ FAIL"

    if is_correct:
        passed += 1
    else:
        failed += 1

    print(f"\n  {status}  [{prediction:15s}] ({confidence:.1f}%)")
    print(f"         Text score: {text_score:.1f}%")
    print(f"         Input: \"{text[:60]}{'...' if len(text)>60 else ''}\"")

print("\n" + "="*65)
print(f"  Results: {passed}/{len(TEST_CASES)} passed  |  {failed} failed")
print("="*65 + "\n")
