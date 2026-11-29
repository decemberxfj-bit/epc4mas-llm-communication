# Model provenance and reproduction access

The model roles below belong to the research associated with **Epistemic Progress Certificates for Finite Multi-Agent Communication: An MCTK-Based Study with LLM Integration**. They describe the historical batches separately.

| Batch | Teacher role | Student role | Scope |
|---|---|---|---|
| M5.5 Pilot | GLM-5.3 | GLM-5.3 | Both historical roles used GLM-5.3; the student role must not be retrospectively relabeled DeepSeek. |
| M6.3 development pretest | No teacher discussion | DeepSeek-V4.1-Flash | A student development pretest, not a teacher-discussion batch. |
| M6.4 formal batch | GLM-5.3 | DeepSeek-V4.1-Flash | Teacher communication and student original-answer, note and transfer roles used separate services. |

## Commercial service

GLM-5.3 was accessed through **Zhipu AI's BigModel Open Platform commercial paid API**. Researchers seeking future access obtain the corresponding service from the provider under its applicable terms. Disclosure of the service used in the research does not imply permission to redistribute raw service records, account information or model weights, and does not imply provider endorsement. Continued availability of the historical service instance is not guaranteed.

## Intranet student deployment

The DeepSeek-V4.1-Flash student service was deployed on the **National Supercomputing Center in Shenzhen intranet**, separately from the teacher API. The Center has allowed corresponding author **Xingwang Xu** to provide controlled invocation support to external researchers. Researchers may contact him to request the approved procedure and arrange access to the deployment.

**Invocation is paid.** Arrangements remain subject to applicable security requirements, resource availability and the access procedure. No price or payment mechanism has been specified in this statement. This support does not promise a public endpoint, free, anonymous or immediate access, or indefinite availability of the same historical deployment. Internal addresses, credentials, model weights and network topology are not provided.

## What the provenance establishes

Historical weight hashes, quantization, fine-tuning, checkpoints and deployment build identifiers have not been confirmed. A model name is not sufficient to recover a historical inference instance. Even access to a nominally identical model does not guarantee identical future responses, service behavior or experimental outcomes.

All participating teacher and student roles across M5.5, M6.3 and M6.4 were played by LLMs; M6.3 involved no teacher discussion. No real human students participated, and no real student answer sheets were collected. The study had no grant funding or special acknowledgments. ChatGPT and OpenAI Codex assisted research and manuscript work; they are tools, not additional paper authors.

Saved experimental evidence, disclosure of model/service provenance, and arrangements for future paid access are distinct. The formal guarantee concerns the specified finite communication abstraction and permitted executions. It does not certify arbitrary LLM-generated text or service availability. All sixteen historical formal communication completions involved program substitution, with zero autonomous teacher completions; these facts do not demonstrate improved student learning or transfer.

See [README.md](README.md) for the supplied models and saved evidence, [CODE_AND_DATA_AVAILABILITY.md](CODE_AND_DATA_AVAILABILITY.md) for exclusions and input gaps, and [LICENSES_AND_NOTICES.md](LICENSES_AND_NOTICES.md) for file-specific licensing boundaries. No raw requests or responses are reproduced in this statement.
