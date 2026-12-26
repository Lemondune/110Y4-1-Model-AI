# HOYA 110Y4-1

## Release identity
- Checkpoint: chatQ_gop3d_s4/best_GRU.pt
- Selected checkpoint: epoch 8 / best epoch 8
- Validation: 4.119239 bit/token (val_reply)
- HOYA founding date: 20/12/2026 07:41
- Release assembled: 25/12/2026
- Runtime: chat_bitnet.exe (AVX2 INT8-activation kernel)

## Files
| File | Size |
|---|---:|
| model.bin | 390,372 bytes (381.22 KiB) |
| vocab.txt | 32,543 bytes |
| chat_bitnet.exe | 183,808 bytes |
| Total | 606,723 bytes |

## Quantization
- Embedding (emb.weight): int3sym, 8 levels {-3.5,-2.5,-1.5,-0.5,0.5,1.5,2.5,3.5}, row alpha = row_absmean / 2.
- GRU input-hidden (gru.weight_ih): int2sym, 4 levels {-1.5,-0.5,0.5,1.5}, row alpha = row_absmean * 1.3.
- GRU hidden-hidden (gru.weight_hh): int2sym, same levels and alpha.
- MLP projection (f.weight): int4sym, 16 levels {-7.5,-6.5,...,-0.5,0.5,...,6.5,7.5}, row alpha = row_absmean / 4.
- Bias vectors (bias, gru.bias_ih, gru.bias_hh, f.bias): FP16.
- Runtime expands packed weights at load; AVX2 matvec quantizes each activation vector to signed INT8 per matvec.

## Validation and performance
- BO2: 50 prompts, 50 responses.
- Exact duplicate response count: 8 extra responses beyond the first occurrence (42 unique response strings; 6 repeated-answer groups).
- bench.py with this release executable/model/vocabulary and bo2.txt; one warm-up excluded, five measured runs.
- Rates: 4600.433, 4574.960, 4635.972, 4622.732, 4539.379 whitespace-counted output units/s.
- Median: 4600.433 units/s (median elapsed 81.949 ms; 377 output units per run).
- Benchmark counts whitespace-separated output units, not tokenizer IDs.

## SHA-256
model.bin: c09c8512d0bad1991a60465d5600717300334440352028adb54fb09dfa551333

## GGUF SHA-256
705a984e19e34b55fa74e6943302a2c8754eec4ed7787103f7a2f7c13c395d3e

## Run
From this directory, execute: chat_bitnet.exe model.bin vocab.txt


## GGUF export note
- HOYA_110Y4-1.gguf is an export/interchange artifact (GGUF v3), containing dequantized F16 tensors plus I8 coefficients and F16 row scales.
- The custom hoya-gru architecture is not currently supported by llama.cpp; do not treat this GGUF as a directly runnable llama.cpp model.
- The canonical runnable model remains model.bin (381 KiB) with chat_bitnet.exe and vocab.txt.
- See SPEC.md for tensor/metadata details and verify_gguf.py for structural validation.
