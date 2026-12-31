#!/usr/bin/env python3
"""
Kana Practice - Hiragana and Katakana pronunciation practice tool
with selectable rows (basic, voiced, yōon), flexible Romaji, and reverse modes.
"""

import os
import random

HIRAGANA_BY_ROW = {
    'a': {'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o'},
    'k': {'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko'},
    's': {'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so'},
    't': {'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to'},
    'n': {'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no'},
    'h': {'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho'},
    'm': {'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo'},
    'y': {'や': 'ya', 'ゆ': 'yu', 'よ': 'yo'},
    'r': {'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro'},
    'w': {'わ': 'wa', 'を': 'wo', 'ん': 'n'},
    'g': {'が': 'ga', 'ぎ': 'gi', 'ぐ': 'gu', 'げ': 'ge', 'ご': 'go'},
    'z': {'ざ': 'za', 'じ': 'ji', 'ず': 'zu', 'ぜ': 'ze', 'ぞ': 'zo'},
    'd': {'だ': 'da', 'ぢ': 'ji', 'づ': 'zu', 'で': 'de', 'ど': 'do'},
    'b': {'ば': 'ba', 'び': 'bi', 'ぶ': 'bu', 'べ': 'be', 'ぼ': 'bo'},
    'p': {'ぱ': 'pa', 'ぴ': 'pi', 'ぷ': 'pu', 'ぺ': 'pe', 'ぽ': 'po'},
    'v': {'ゔ': 'vu'},
    'ky': {'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo'},
    'sh': {'しゃ': 'sha', 'しゅ': 'shu', 'しょ': 'sho'},
    'ch': {'ちゃ': 'cha', 'ちゅ': 'chu', 'ちょ': 'cho'},
    'ny': {'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo'},
    'hy': {'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo'},
    'my': {'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo'},
    'ry': {'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo'},
    'gy': {'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo'},
    'j': {'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo'},
    'by': {'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'byo'},
    'py': {'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo'},
}

KATAKANA_BY_ROW = {
    'a': {'ア': 'a', 'イ': 'i', 'ウ': 'u', 'エ': 'e', 'オ': 'o'},
    'k': {'カ': 'ka', 'キ': 'ki', 'ク': 'ku', 'ケ': 'ke', 'コ': 'ko'},
    's': {'サ': 'sa', 'シ': 'shi', 'ス': 'su', 'セ': 'se', 'ソ': 'so'},
    't': {'タ': 'ta', 'チ': 'chi', 'ツ': 'tsu', 'テ': 'te', 'ト': 'to'},
    'n': {'ナ': 'na', 'ニ': 'ni', 'ヌ': 'nu', 'ネ': 'ne', 'ノ': 'no'},
    'h': {'ハ': 'ha', 'ヒ': 'hi', 'フ': 'fu', 'ヘ': 'he', 'ホ': 'ho'},
    'm': {'マ': 'ma', 'ミ': 'mi', 'ム': 'mu', 'メ': 'me', 'モ': 'mo'},
    'y': {'ヤ': 'ya', 'ユ': 'yu', 'ヨ': 'yo'},
    'r': {'ラ': 'ra', 'リ': 'ri', 'ル': 'ru', 'レ': 're', 'ロ': 'ro'},
    'w': {'ワ': 'wa', 'ヲ': 'wo', 'ン': 'n'},
    'g': {'ガ': 'ga', 'ギ': 'gi', 'グ': 'gu', 'ゲ': 'ge', 'ゴ': 'go'},
    'z': {'ザ': 'za', 'ジ': 'ji', 'ズ': 'zu', 'ゼ': 'ze', 'ゾ': 'zo'},
    'd': {'ダ': 'da', 'ヂ': 'ji', 'ヅ': 'zu', 'デ': 'de', 'ド': 'do'},
    'b': {'バ': 'ba', 'ビ': 'bi', 'ブ': 'bu', 'ベ': 'be', 'ボ': 'bo'},
    'p': {'パ': 'pa', 'ピ': 'pi', 'プ': 'pu', 'ペ': 'pe', 'ポ': 'po'},
    'v': {'ヴ': 'vu'},
    'ky': {'キャ': 'kya', 'キュ': 'kyu', 'キョ': 'kyo'},
    'sh': {'シャ': 'sha', 'シュ': 'shu', 'ショ': 'sho'},
    'ch': {'チャ': 'cha', 'チュ': 'chu', 'チョ': 'cho'},
    'ny': {'ニャ': 'nya', 'ニュ': 'nyu', 'ニョ': 'nyo'},
    'hy': {'ヒャ': 'hya', 'ヒュ': 'hyu', 'ヒョ': 'hyo'},
    'my': {'ミャ': 'mya', 'ミュ': 'myu', 'ミョ': 'myo'},
    'ry': {'リャ': 'rya', 'リュ': 'ryu', 'リョ': 'ryo'},
    'gy': {'ギャ': 'gya', 'ギュ': 'gyu', 'ギョ': 'gyo'},
    'j': {'ジャ': 'ja', 'ジュ': 'ju', 'ジョ': 'jo'},
    'by': {'ビャ': 'bya', 'ビュ': 'byu', 'ビョ': 'byo'},
    'py': {'ピャ': 'pya', 'ピュ': 'pyu', 'ピョ': 'pyo'},
}

ROMAJI_ALIASES = {
    'し': ('shi', 'si'), 'シ': ('shi', 'si'),
    'ち': ('chi', 'ti'), 'チ': ('chi', 'ti'),
    'つ': ('tsu', 'tu'), 'ツ': ('tsu', 'tu'),
    'ふ': ('fu', 'hu'), 'フ': ('fu', 'hu'),
    'を': ('wo', 'o'), 'ヲ': ('wo', 'o'),
    'ん': ('n', 'nn', "n'"), 'ン': ('n', 'nn', "n'"),
    'じ': ('ji', 'zi'), 'ジ': ('ji', 'zi'),
    'ぢ': ('ji', 'di', 'dji'), 'ヂ': ('ji', 'di', 'dji'),
    'づ': ('zu', 'du', 'dzu'), 'ヅ': ('zu', 'du', 'dzu'),
    'しゃ': ('sha', 'sya'), 'シャ': ('sha', 'sya'),
    'しゅ': ('shu', 'syu'), 'シュ': ('shu', 'syu'),
    'しょ': ('sho', 'syo'), 'ショ': ('sho', 'syo'),
    'ちゃ': ('cha', 'tya', 'cya'), 'チャ': ('cha', 'tya', 'cya'),
    'ちゅ': ('chu', 'tyu', 'cyu'), 'チュ': ('chu', 'tyu', 'cyu'),
    'ちょ': ('cho', 'tyo', 'cyo'), 'チョ': ('cho', 'tyo', 'cyo'),
    'じゃ': ('ja', 'jya', 'zya'), 'ジャ': ('ja', 'jya', 'zya'),
    'じゅ': ('ju', 'jyu', 'zyu'), 'ジュ': ('ju', 'jyu', 'zyu'),
    'じょ': ('jo', 'jyo', 'zyo'), 'ジョ': ('jo', 'jyo', 'zyo'),
}

BASIC_ROWS = ['a', 'k', 's', 't', 'n', 'h', 'm', 'y', 'r', 'w']
VOICED_ROWS = ['g', 'z', 'd', 'b', 'p', 'v']
YOON_ROWS = ['ky', 'sh', 'ch', 'ny', 'hy', 'my', 'ry', 'gy', 'j', 'by', 'py']

ROW_INFO = [
    ('a', 'A', 'あ/ア'), ('k', 'K', 'か/カ'), ('s', 'S', 'さ/サ'), ('t', 'T', 'た/タ'),
    ('n', 'N', 'な/ナ'), ('h', 'H', 'は/ハ'), ('m', 'M', 'ま/マ'), ('y', 'Y', 'や/ヤ'),
    ('r', 'R', 'ら/ラ'), ('w', 'W', 'わ/ワ'), ('g', 'G', 'が/ガ'), ('z', 'Z', 'ざ/ザ'),
    ('d', 'D', 'だ/ダ'), ('b', 'B', 'ば/バ'), ('p', 'P', 'ぱ/パ'), ('v', 'V', 'ゔ/ヴ'),
    ('ky', 'KY', 'きゃ/キャ'), ('sh', 'SH', 'しゃ/シャ'), ('ch', 'CH', 'ちゃ/チャ'),
    ('ny', 'NY', 'にゃ/ニャ'), ('hy', 'HY', 'ひゃ/ヒャ'), ('my', 'MY', 'みゃ/ミャ'),
    ('ry', 'RY', 'りゃ/リャ'), ('gy', 'GY', 'ぎゃ/ギャ'), ('j', 'J', 'じゃ/ジャ'),
    ('by', 'BY', 'びゃ/ビャ'), ('py', 'PY', 'ぴゃ/ピャ'),
]
VALID_ROWS = {r[0] for r in ROW_INFO}


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def accepted_romaji(item):
    return ROMAJI_ALIASES.get(item['character'], (item['answer'],))


def display_romaji(item):
    if item['character'] in ('ぢ', 'ヂ'):
        return 'ji / di'
    if item['character'] in ('づ', 'ヅ'):
        return 'zu / du'
    return item['answer']


def print_header():
    print("\n" + "=" * 52)
    print("                 Kana Practice")
    print("=" * 52 + "\n")


def print_row_table():
    print("  Basic : " + ", ".join(r.upper() for r in BASIC_ROWS))
    print("  Voiced: " + ", ".join(r.upper() for r in VOICED_ROWS))
    print("  Yōon  : " + ", ".join(r.upper() for r in YOON_ROWS))
    print()


def get_user_selection():
    print("Select practice mode (multiple allowed, e.g. '1 3'):")
    print("  [1] Kana → Romaji (type)")
    print("  [2] Romaji → Kana (type)")
    print("  [3] Romaji → Kana (choice)\n")

    mode_map = {'1': 'normal', '2': 'reverse_type', '3': 'reverse_multi'}
    while True:
        raw = input("Enter choice(s): ").strip().replace(',', ' ').split()
        if not raw:
            print("Select at least one mode.")
            continue
        modes = []
        valid = True
        for token in raw:
            if token in mode_map:
                if mode_map[token] not in modes:
                    modes.append(mode_map[token])
            else:
                print(f"Invalid choice: '{token}'. Enter 1, 2, or 3.")
                valid = False
                break
        if valid and modes:
            break

    print("\nSelect script:")
    print("  [1] Hiragana (あいうえお)")
    print("  [2] Katakana (アイウエオ)")
    print("  [3] Both\n")

    while True:
        c = input("Enter choice (1/2/3): ").strip()
        if c == '1':
            char_type = 'hiragana'
            break
        if c == '2':
            char_type = 'katakana'
            break
        if c == '3':
            char_type = 'both'
            break
        print("Invalid choice. Enter 1, 2, or 3.")

    print("\n" + "-" * 52)
    print("Select rows:")
    print("-" * 52)
    print_row_table()
    print("Shortcuts: 'basic', 'voiced', 'yoon', 'all', or e.g. 'a k s sh'\n")

    while True:
        row_input = input("Enter rows: ").strip().lower()
        if row_input == 'all':
            selected_rows = [r[0] for r in ROW_INFO]
            break
        if row_input == 'basic':
            selected_rows = list(BASIC_ROWS)
            break
        if row_input == 'voiced':
            selected_rows = list(VOICED_ROWS)
            break
        if row_input in ('yoon', 'yōon'):
            selected_rows = list(YOON_ROWS)
            break

        tokens = row_input.replace(',', ' ').split()
        selected_rows = []
        valid = True
        for token in tokens:
            if token in VALID_ROWS:
                if token not in selected_rows:
                    selected_rows.append(token)
            else:
                print(f"Invalid row: '{token}'.")
                valid = False
                break
        if valid and selected_rows:
            break
        if valid:
            print("Select at least one row.")

    print(f"\nSelected rows: {', '.join(r.upper() for r in selected_rows)}")
    return modes, char_type, selected_rows


def build_practice_queue(modes, char_type, selected_rows):
    base = []
    if char_type in ('hiragana', 'both'):
        for row in selected_rows:
            for kana, romaji in HIRAGANA_BY_ROW.get(row, {}).items():
                base.append({'character': kana, 'answer': romaji, 'type': 'Hiragana'})

    if char_type in ('katakana', 'both'):
        for row in selected_rows:
            for kana, romaji in KATAKANA_BY_ROW.get(row, {}).items():
                base.append({'character': kana, 'answer': romaji, 'type': 'Katakana'})

    queue = [{**item, 'mode': mode} for mode in modes for item in base]
    random.shuffle(queue)
    return queue


def generate_multiple_choice(correct_item, queue):
    seen = {correct_item['character']}
    pool = []
    for item in queue:
        if item['type'] == correct_item['type'] and item['character'] not in seen:
            seen.add(item['character'])
            pool.append(item)

    random.shuffle(pool)
    wrong_choices = pool[:3]

    if len(wrong_choices) < 3:
        table = KATAKANA_BY_ROW if correct_item['type'] == 'Katakana' else HIRAGANA_BY_ROW
        fallback = [
            {'character': k, 'answer': r, 'type': correct_item['type']}
            for row in table.values()
            for k, r in row.items()
            if k not in seen
        ]
        random.shuffle(fallback)
        wrong_choices.extend(fallback[:3 - len(wrong_choices)])

    choices = [correct_item] + wrong_choices
    random.shuffle(choices)
    return choices


def run_practice(queue):
    correct = 0
    wrong = 0
    wrong_answers = []
    total = len(queue)

    mode_labels = {
        'normal': 'Kana → Romaji',
        'reverse_type': 'Romaji → Kana (type)',
        'reverse_multi': 'Romaji → Kana (choice)',
    }

    for i, item in enumerate(queue, 1):
        clear_screen()
        print(f"\n  [{i}/{total}]  {item['type']}  |  {mode_labels[item['mode']]}\n")

        if item['mode'] == 'reverse_multi':
            print(f"\n          {display_romaji(item)}\n")
            choices = generate_multiple_choice(item, queue)
            for idx, choice in enumerate(choices, 1):
                print(f"    [{idx}]  {choice['character']}")
            print()
            valid_nums = [str(n) for n in range(1, len(choices) + 1)]
            while True:
                ans = input(f"  Choice (1-{len(choices)}, or 'quit'): ").strip().lower()
                if ans == 'quit':
                    return correct, wrong, wrong_answers
                if ans in valid_nums:
                    picked = choices[int(ans) - 1]['character']
                    if picked == item['character']:
                        print("  ✓ Correct!")
                        correct += 1
                    else:
                        print(f"  ✗ Wrong! Expected: {item['character']}")
                        wrong += 1
                        wrong_answers.append({**item, 'userTyped': picked})
                    break
                print(f"  Enter 1-{len(choices)}.")

        elif item['mode'] == 'reverse_type':
            print(f"\n          {display_romaji(item)}\n")
            ans = input(f"  Type {item['type']} character (or 'quit'): ").strip()
            if ans.lower() == 'quit':
                break
            if ans == item['character']:
                print("  ✓ Correct!")
                correct += 1
            else:
                print(f"  ✗ Wrong! Expected: {item['character']}")
                wrong += 1
                wrong_answers.append({**item, 'userTyped': ans})

        else:
            print(f"\n          {item['character']}\n")
            ans = input("  Romaji (or 'quit'): ").strip().lower()
            if ans == 'quit':
                break
            if ans in accepted_romaji(item):
                print("  ✓ Correct!")
                correct += 1
            else:
                print(f"  ✗ Wrong! Expected: {display_romaji(item)}")
                wrong += 1
                wrong_answers.append({**item, 'userTyped': ans})

    return correct, wrong, wrong_answers


def show_results(correct, wrong, wrong_answers):
    clear_screen()
    total = correct + wrong
    print("\n" + "=" * 52)
    print("               Practice Complete")
    print("=" * 52)

    if total == 0:
        print("\n  No characters practiced.\n")
        return

    pct = round((correct / total) * 100)
    print(f"\n  Score: {pct}%  (Correct: {correct} | Wrong: {wrong} | Total: {total})")

    if wrong_answers:
        print("\n" + "-" * 52)
        print("  Characters to Review:")
        print("-" * 52)
        for item in wrong_answers:
            expected = display_romaji(item) if item['mode'] == 'normal' else item['character']
            print(f"    {item['character']} ({item['type']}, {display_romaji(item)}) — expected: {expected} | you: {item['userTyped']}")
        print("-" * 52)
    print()


def main():
    while True:
        clear_screen()
        print_header()
        modes, char_type, selected_rows = get_user_selection()
        queue = build_practice_queue(modes, char_type, selected_rows)

        while True:
            correct, wrong, wrong_answers = run_practice(queue)
            show_results(correct, wrong, wrong_answers)

            if wrong_answers:
                retry = input("Practice missed only? (y/n): ").strip().lower()
                if retry == 'y':
                    queue = [{k: item[k] for k in ('character', 'answer', 'type', 'mode')} for item in wrong_answers]
                    random.shuffle(queue)
                    continue
            break

        again = input("New session? (y/n): ").strip().lower()
        if again != 'y':
            print("\nSayonara!\n")
            break


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGoodbye!\n")
