
#執行指令：py -X utf8 .\lesson02.py
#執行結果：
#PS C:\Users\LSS\Documents\1151\LLM> py -X utf8 .\lesson02.py
#
#起始輸入：土壤偏乾 建議
#第 1 輪，上下文：土壤偏乾 建議
#  候選 檢查灌溉：2/2 = 100.0%
#  選擇：檢查灌溉
#第 2 輪，上下文：建議 檢查灌溉
#  候選 <END>：2/2 = 100.0%
#  選擇：<END>
#結果： 土壤偏乾 建議 檢查灌溉
#
#起始輸入：土壤偏濕 建議
#第 1 輪，上下文：土壤偏濕 建議
#  候選 暫緩灌溉：1/1 = 100.0%
#  選擇：暫緩灌溉
#第 2 輪，上下文：建議 暫緩灌溉
#  候選 <END>：1/1 = 100.0%
#  選擇：<END>
#結果： 土壤偏濕 建議 暫緩灌溉


from collections import Counter, defaultdict

records = [
    "土壤偏乾 建議 檢查灌溉",
    "土壤偏乾 建議 檢查灌溉",
    "土壤偏濕 建議 暫緩灌溉",
]
end_token = "<END>"

# 用相鄰的兩個 token 當索引，統計第三個 token。
next_token_counts = defaultdict(Counter)
for record in records:
    tokens = record.split() + [end_token]
    for first, second, following in zip(tokens, tokens[1:], tokens[2:]):
        next_token_counts[(first, second)][following] += 1

# 用同一張統計表，測試乾、濕兩種起始情境。
#for prompt in ["土壤偏乾 建議", "土壤偏濕 建議"]:
for prompt in ["土壤偏乾 建議", "土壤偏濕 建議", "土壤過濕 建議"]:
    generated = prompt.split()
    print(f"\n起始輸入：{prompt}")

    for step in range(1, 6):
        context = tuple(generated[-2:])
        candidates = next_token_counts.get(context)

        if not candidates:
            print(f"找不到接續紀錄：{' '.join(context)}")
            break

        print(f"第 {step} 輪，上下文：{' '.join(context)}")
        total = sum(candidates.values())
        for token, count in candidates.most_common():
            print(f"  候選 {token}：{count}/{total} = {count / total:.1%}")

        selected, _ = candidates.most_common(1)[0]
        print(f"  選擇：{selected}")
        if selected == end_token:
            break

        generated.append(selected)

    print("結果：", " ".join(generated))