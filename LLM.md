
## 教學資源：
- [[1hr Talk] Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (59:47)[英文轉錄稿](https://youtube2text.diguardia.org/v/1hr-talk-intro-to-large-language-models-zjkBMFhNj_g?utm_source=chatgpt.com)<br>由前 OpenAI 創始成員 Andrej Karpathy 主講，被公認為最適合建立 LLM 整體直覺的入門演講。不講繁瑣數學，直接帶你了解模型運作原理、訓練流程（預訓練與微調）、安全性議題及未來發展方向。
- [LLM模型本地部署可行性深度分析](https://www.youtube.com/watch?v=HJpHTWM2BPA&list=PLGEKe7t4HiX3n2nfVQzlXAJdYa50-1LSy&index=1) | [{llama.cpp ollama及open-webui的使用介绍}](https://watermelonwater.tech/archives/llama.cpp%20ollama%E5%8F%8Aopen-webui%E7%9A%84%E4%BD%BF%E7%94%A8%E4%BB%8B%E7%BB%8D)
- [大型語言模型-[初階]建立基於RAG方案的專屬私有知識庫教學](https://www.youtube.com/watch?v=VQKgPJSYtqE&list=PLwNfIjftbYZEwVbtU6I72QbIpa0M4Gefg)

# LLM
LLM 是 Large Language Model（大型語言模型） 的縮寫，是一種利用大量文字資料訓練的人工智慧模型，能夠理解、生成及推理自然語言。是一種基於深度學習技術的人工智慧模型，專門用於理解、生成與處理人類語言。

學習 LLM（大型語言模型）可以根據你的背景與目標，分為應用開發與底層原理兩條路徑。建議採取「由淺入深、先用後學」的策略，以下是系統化的學習路線圖：

### LLM 的限制
#### 幻覺（Hallucination）


# Llama
Llama（Large Language Model Meta AI） 是由 Meta（Facebook 母公司） 所開發的一系列大型語言模型（LLM），類似於 OpenAI 的 GPT、Google 的 Gemini、Anthropic 的 Claude。

Llama 的特色是：
- 開源程度較高
- 可自行下載部署
- 適合學術研究與企業客製化
- 支援本地端（Edge Device）執行

# 何謂 Ollama？
Ollama 是一套讓你能夠在自己的電腦上快速執行大型語言模型（LLM）的開源平台。<br>簡單來說：Ollama = 在本機執行 ChatGPT、Llama、Mistral、Gemma 等 AI 模型的工具。

為什麼 Ollama 很受歡迎？
過去執行 LLM 需要：
安裝 CUDA
配置 Python 環境
處理模型格式
管理 VRAM

# 何謂 RAG？
RAG（Retrieval-Augmented Generation） 的中文稱為：檢索增強生成。是一種讓大型語言模型（LLM）先查資料，再回答問題的技術。


# 何謂 GGML？[ggml.ai](https://ggml.ai/) []
GGML（Georgi Gerganov Machine Learning） 是一個專為在 CPU 上執行大型語言模型（LLM）而設計的高效率機器學習推論函式庫。<br>GGML 是讓 Llama 等大型模型能在一般電腦、筆電、MacBook 或 Raspberry Pi 上執行的底層技術。它由 Georgi Gerganov 開發，最初是為了執行 Meta 的 LLaMA 模型而設計，後來成為許多本地端 AI 工具的核心。

GGML 的出現背景
<br>早期執行 LLM 通常需要：LLaMA 7B FP16
- NVIDIA GPU
- CUDA
- 大量 VRAM

一般筆電根本無法執行。GGML 的目標是：

ggml 是由 Georgi Gerganov 開發的開源 C/C++ 張量運算函式庫，專注於在一般消費級硬體與邊緣裝置上執行高效的機器學習模型推論。它也是 llama.cpp 與 whisper.cpp 等知名專案的底層運算引擎。

核心特色：
- 輕量與零外部依賴：以純 C/C++ 撰寫，核心精簡、無第三方相依套件，可在執行期間做到零動態記憶體配置（zero memory allocations during runtime），便於跨平台部署。
- 整數量化支援：支援 2-bit 至 8-bit 整數量化（如 Q4_K_M、Q5_K_M、Q8_0）與微縮放格式，大幅降低記憶體佔用並提升推論速度。
- 廣泛硬體與多後端支援：支援 CPU（x86、ARM、RISC-V 等 SIMD 最佳化）、GPU、NPU 與瀏覽器（WebAssembly），涵蓋 CUDA、Metal、Vulkan 等後端。
- GGUF 格式生態：早期同名二進位模型格式已由 GGUF 取代，現廣泛用於大型語言模型、語音辨識（Whisper）與多模態模型封裝與本機推論。

常見相關專案：
- llama.cpp：基於 ggml 的 LLM 推論工具，支援 GGUF 模型與多種量化方式。
- whisper.cpp：基於 ggml 的語音轉文字（ASR）推論實作。
- Ollama / LM Studio 等應用：許多本機 AI 桌面或服務工具皆整合了 ggml / llama.cpp 生態系來執行模型。



# 何謂 [GGUF](https://huggingface.co/docs/hub/gguf)？
GGUF（GPT-Generated Unified Format） 是目前本地端大型語言模型（LLM）最常見的模型檔案格式之一，專門用於 llama.cpp、Ollama、LM Studio、Jan、text-generation-webui 等工具。<br>簡單來說：GGUF 就像是 LLM 的「安裝檔」或「封裝格式」，將模型權重、參數與設定資訊打包在一個檔案中。

GGUF 是專為大型語言模型（LLM）本地推論設計的單一二進位檔案格式，由 llama.cpp 開發者 Georgy Gerganov（@ggerganov）推出，用來取代早期的 GGML 格式。它將模型權重張量、分詞器（Tokenizer）與中繼資料（如架構設定、提示詞模板）封裝在同一檔案中，支援快速載入與記憶體映射。

核心特色：
- 單檔整合與可擴充性：免去管理多個分散設定檔與權重檔的麻煩，並可新增中繼資料而不破壞相容性。
- CPU / GPU 彈性運算：可在純 CPU 上執行，也能將部分或全部模型層卸載至 GPU 協同運算。
- 支援多種量化等級：可從 2-bit 到 8-bit 乃至更低位元壓縮，降低記憶體與顯存需求。

常見量化等級：
- Q4_K_M：4-bit 混合量化中階配置，通常將檔案體積縮減約 50%–70%，同時保留約 90%–95% 推理品質，是本地部署最常用的平衡選擇。
- Q8_0：8-bit 量化，體積約為原始 FP16 的一半，品質最接近原始模型，適合記憶體或顯存充裕的裝置。
- Q2_K / 極限低位元或 IQ 系列：壓縮率更高、占用空間更小，但極低位元可能明顯影響推理或寫程式準確度。

常見支援工具與平台：
- 推論引擎與桌面工具：llama.cpp、Ollama、LM Studio、koboldcpp、GPT4All、Jan 等。
- 模型來源與文件：可參考 Hugging Face 的 GGUF 說明文件，或前往平台下載已轉換好的 .gguf 模型檔。




