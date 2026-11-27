"""
執行指令：py -X utf8 .\lesson01.py
執行結果：
PS C:\Users\LSS\Documents\1151\LLM> py -X utf8 .\lesson01.py                     

第 1 輪，目前 token：土壤偏乾
  候選 建議：2/2 = 100.0%
  選擇：建議

第 2 輪，目前 token：建議
  候選 檢查灌溉：2/3 = 66.7%
  候選 暫緩灌溉：1/3 = 33.3%
  選擇：檢查灌溉

第 3 輪，目前 token：檢查灌溉
  候選 <END>：2/2 = 100.0%
  選擇：<END>

結果： 土壤偏乾 建議 檢查灌溉

"""
from collections import Counter, defaultdict

records = [
    "土壤偏乾 建議 檢查灌溉",
    "土壤偏乾 建議 檢查灌溉",
    "土壤偏濕 建議 暫緩灌溉",
]
end_token = "<END>"

# 學習每個 token 後面出現過哪些 token，以及各出現幾次。
next_token_counts = defaultdict(Counter)
for record in records:
    tokens = record.split() + [end_token]
    for current, following in zip(tokens, tokens[1:]):
        next_token_counts[current][following] += 1

# 從一個起始 token 開始，逐輪預測和生成。
generated = ["土壤偏濕"]
for step in range(1, 6):
    current = generated[-1]
    candidates = next_token_counts.get(current)
    if not candidates:
        print(f"沒有「{current}」的接續紀錄，停止。")
        break

    total = sum(candidates.values())
    print(f"\n第 {step} 輪，目前 token：{current}")
    for token, count in candidates.most_common():
        print(f"  候選 {token}：{count}/{total} = {count / total:.1%}")

    selected, _ = candidates.most_common(1)[0]
    print(f"  選擇：{selected}")
    if selected == end_token:
        break
    generated.append(selected)

print("\n結果：", " ".join(generated))