# HOYA 110Y4-1   Release Specification

## Identity
- Name: HOYA 110Y4-1
- Architecture metadata: hoya-gru
- HOYA founding date: 20/12/2026 07:41
- Checkpoint: chatQ_gop3d_s4, epoch 8
- Validation: **4.119239 bit/token**
- Canonical executable model: **model.bin**, 390,372 bytes (381.22 KiB)
- Packed model SHA256: `c09c8512d0bad1991a60465d5600717300334440352028adb54fb09dfa551333`

## Runtime performance
- Five-run benchmark median: **4,600 units/s**
- Measured exact median: 4,600.433 whitespace-counted units/s.
- Benchmark basis: bench.py, BO2 set, one warm-up excluded. Units are whitespace-separated output units, not tokenizer IDs.

## Quantization
| Component | Format | Levels | Row scale |
|---|---|---|---|
| Embedding | int3sym | {-3.5,-2.5,-1.5,-0.5,0.5,1.5,2.5,3.5} | row_absmean / 2 |
| GRU input-hidden | int2sym | {-1.5,-0.5,0.5,1.5} | row_absmean * 1.3 |
| GRU hidden-hidden | int2sym | {-1.5,-0.5,0.5,1.5} | row_absmean * 1.3 |
| MLP projection | int4sym | 16 half-step levels from -7.5 to 7.5 | row_absmean / 4 |
| Bias vectors | FP16 |   |   |

## GGUF v3 export
- File: `HOYA_110Y4-1.gguf`
- Architecture/name metadata: `hoya-gru` / `HOYA 110Y4-1`
- Dimensions: vocabulary 4000, embedding 128, hidden 384.
- Includes dequantized F16 weight tensors, F16 biases, signed I8 packed-coefficient tensors, F16 row-alpha tensors, and all 4000 vocabulary tokens.
- Tensor data alignment: 32 bytes.
- GGUF is an **export/interchange artifact**. **llama.cpp does not currently support the custom `hoya-gru` architecture**, so this GGUF is not a promise of direct llama.cpp inference.
- The **381 KiB `.bin` model is the canonical runnable release** with `chat_bitnet.exe` and `vocab.txt`.

## Integrity
- SHA256 of canonical `model.bin`: `c09c8512d0bad1991a60465d5600717300334440352028adb54fb09dfa551333`
- GGUF SHA256: 705a984e19e34b55fa74e6943302a2c8754eec4ed7787103f7a2f7c13c395d3e.
