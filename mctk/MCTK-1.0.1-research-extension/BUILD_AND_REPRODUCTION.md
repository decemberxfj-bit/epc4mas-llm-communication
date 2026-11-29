# Build and reproduction

Unless explicitly labeled as an internal historical record, repository paths in this document are relative to the unified repository root (`public_payload/`). The MCTK subtree is `mctk/MCTK-1.0.1-research-extension/`; historical build inputs are at `mctk/build_context/historical_project/`. The historical scripts and patch chain are included verbatim. The commands below have NOT been executed in this review.

# 构建与复现说明草案：基于已保存的M3脚本

本轮没有构建或运行。本说明给出未来读者在独立目录尝试构建时的来源可追溯路径；不保证现代工具链必然成功，不声称复现全部科学实验。

## 1. 两种目录职责

- `mctk/MCTK-1.0.1-research-extension/`：原包结构加全部18份研究源码新增/修改的整合快照。原供应包中的生成文件、缓存和旧产物保留供应身份；不能把它们当成已按研究扩展重建的二进制。
- `mctk/build_context/historical_project/`：供未来构建的历史项目布局，含原字节的`scripts/build_m3.sh`、`scripts/compile_m3_tree.sh`、`patches/compat`、`patches/m1`、`patches/m2`、`patches/m3`及`sources/MCTK-1.0.1.tar.gz`。它从锁定原包重新展开并按顺序应用既有补丁，避免在已集成目录重复打补丁。

新整合文档不改变这套历史脚本。只有具备实际构建环境后执行其命令，才能确认新产物；文件哈希与结构检查不能代替编译。

## 2. 历史环境和所需能力

内部历史记录`results/m3/m3-release/environment.txt`记录Linux/WSL2 x86_64、gcc15.2.0、GNU Make4.4.1、Bison3.8.2、Flex2.6.4。产物为32位i386 ELF。编译机须支持`gcc -m32`及对应32位头文件、库、链接器；还需Bash、GNU tar、patch、sha256sum、make、ranlib及脚本使用的常规Unix工具。未检查本机当前是否满足这些条件，不提供未核实的系统包安装命令。公开环境摘要见`evidence/mctk-historical-build/build_environment.md`，公开原行号摘录见该目录`compile_log_excerpt.txt`；它们不替代完整内部日志。

历史M3构建没有单独传入`--disable-zchaff`。原日志明确zChaff不会链接；不能用其他基线脚本的参数替代M3记录。保留上游源码/组件并不表示每个可选组件都被该次构建链接。

## 3. 未来构建命令示例（本轮未执行）

先把`mctk/build_context/historical_project/`复制到读者自己选择的独立可写工作目录。在该副本根目录中，可用下列**由实际脚本接口导出的示例**：

```bash
sha256sum sources/MCTK-1.0.1.tar.gz
bash scripts/build_m3.sh reader_rebuild01
```

第一条应得到`fd186373f45c4132344334b9ef6ff878bc077f1a314352198b1c2e8ed5dd6e51`。`reader_rebuild01`是示例新tag，必须满足脚本的字母/数字/下划线/横线规则，并且`build/reader_rebuild01`及`results/m3/reader_rebuild01`均不存在；如已存在，应选择新tag，不覆盖历史目录。

脚本预期创建：

```text
build/reader_rebuild01/MCTK-1.0.1/
results/m3/reader_rebuild01/build.log
results/m3/reader_rebuild01/compile.log
results/m3/reader_rebuild01/environment.txt
results/m3/reader_rebuild01/build_inputs.sha256
results/m3/reader_rebuild01/binary_identity.txt
```

这些是脚本中的输出路径，不是本任务声称已经存在的新构建结果。脚本仅构建并记录身份，没有执行论文模型查询。

## 4. 实际流程与警示

build_m3.sh首先检查目标目录不存在，随后创建新的 build/results 目录，开始记录构建日志、构建起始时间和环境信息；之后校验原始 tar 的 SHA-256、记录构建输入哈希，并在解包时排除旧的编译产物和缓存文件。随后依次应用compat、M1、M2、M3现有补丁，再调用`compile_m3_tree.sh`。

**不要加`--prepare-only`来准备完整研究版**：该历史选项在M2之后、M3之前退出，用于早期开发树准备。

`compile_m3_tree.sh`使用以下历史参数：

```bash
LEGACY_FLAGS='-m32 -O2 -g -std=gnu89 -fcommon -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion'
```

CUDD编译显式给出`SIZEOF_VOID_P=4`、`SIZEOF_LONG=4`、`SIZEOF_INT=4`，NuSMV configure使用`--cache-file=/dev/null`，make的CC、LINKER、LINK都按脚本设置。CUDD和NuSMV的相对链接由原构建过程处理；ZIP/Windows解压时的链接表现不能当作新平台运行成功证据。

不建议直接在整合源码目录运行其保留的旧`config.status`或增量make：这些供应生成物不是本轮针对新目录生成。不要删除或替换本交付目录中的原证据来尝试编译；使用上述独立历史布局副本产生新输出。

## 5. 构建成功与研究复现不同

未来即使构建完成，也只能先说明获得了一个新二进制。编译器、时间戳、调试信息、路径等可能改变二进制SHA；不能要求它必然等于历史`8428a40a…`，也不能仅凭不同就判定科学实现变化。应先按本包源码SHA/差异清单核对18份研究源码，再核查新构建日志。

数学模型、题库、独立参照、运行时控制器及真实LLM数据是其他研究制品。此MCTK源码包不替代其逐项证据，也不包含自动重跑收费服务的授权。历史LLM响应、网络状态、教师自主性和学生解题效果均不由“构建成功”推出。

完整集成问题记录位于S3-A03-02内部审查包的`reports/build_integration_findings.md`，未纳入公开目录；本说明已经保留旧生成物、独立构建副本、符号链接及`--prepare-only`的相关限制。本轮未为现代环境重写算法、清除旧科学结果或执行任何研究实验。
