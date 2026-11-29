# Historical build environment — public candidate

This is a newly written extraction from the preserved historical environment file, not a probe of today's machine. Hostname and account/location information are omitted. References such as environment.txt, binary_identity.txt and compile.log below identify the corresponding internal originals retained in the S3-A03-03 review archive; these raw files are not included in this public-candidate directory. The public evidence provided here consists of this historical environment summary and the selected compile_log_excerpt.txt, which does not replace the complete internal logs.

| Field | Historical value | Evidence |
|---|---|---|
| Operating system | Linux / WSL2 | environment.txt:2 |
| Kernel release | 6.18.33.2-microsoft-standard-WSL2 | environment.txt:2 |
| Host architecture | x86_64 | environment.txt:2 |
| GCC | 15.2.0 | environment.txt:3 |
| GNU Make | 4.4.1 | environment.txt:8 |
| Bison | 3.8.2 | environment.txt:14 |
| Flex | 2.6.4 | environment.txt:20 |
| Binary target | ELF 32-bit, Intel i386 | binary_identity.txt:1 |
| Compile target switch | -m32 | compile.log:1,3 |

The compile log records `-m32 -O2 -g -std=gnu89 -fcommon -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types -Wno-error=int-conversion`. CUDD uses `-DHAVE_IEEE_754 -DBSD -DSIZEOF_VOID_P=4 -DSIZEOF_LONG=4 -DSIZEOF_INT=4`. NuSMV configure uses `--cache-file=/dev/null`; the log says zChaff will not be linked. This M3 record must not be replaced by the older baseline script's `--disable-zchaff` option.

The 32-bit requirement comes from the actual compiler flags and ELF description, not from assuming that an x86_64 host creates a 64-bit target. No installation, compiler invocation, configure, make or experiment was performed for this archive.

Original environment SHA-256: `56a781c38063747da78a8a8e02638ef986953608b2438de9c6787b74942cafd8`. Excerpts and full original evidence remain separate; this summary does not reproduce the omitted machine identifier.
