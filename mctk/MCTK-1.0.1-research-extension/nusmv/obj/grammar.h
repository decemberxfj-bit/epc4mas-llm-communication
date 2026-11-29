/* A Bison parser, made by GNU Bison 2.1.  */

/* Skeleton parser for Yacc-like parsing with Bison,
   Copyright (C) 1984, 1989, 1990, 2000, 2001, 2002, 2003, 2004, 2005 Free Software Foundation, Inc.

   This program is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 2, or (at your option)
   any later version.

   This program is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with this program; if not, write to the Free Software
   Foundation, Inc., 51 Franklin Street, Fifth Floor,
   Boston, MA 02110-1301, USA.  */

/* As a special exception, when this file is copied by Bison into a
   Bison output file, you may use that output file without restriction.
   This special exception was added by the Free Software Foundation
   in version 1.24 of Bison.  */

/* Tokens.  */
#ifndef YYTOKENTYPE
# define YYTOKENTYPE
   /* Put the tokens into the symbol table, so that GDB and other debuggers
      know about them.  */
   enum yytokentype {
     CONSTRAINT = 258,
     RESET = 259,
     EVAL = 260,
     STEP = 261,
     LET = 262,
     GOTO = 263,
     MAXU = 264,
     MINU = 265,
     ABU = 266,
     EBU = 267,
     AU = 268,
     EU = 269,
     CONTEXT = 270,
     LAMBDA = 271,
     MODTYPE = 272,
     PROCESS = 273,
     MODULE = 274,
     ASYNC = 275,
     ECKLSPEC = 276,
     COMPUTE = 277,
     LTLSPEC = 278,
     SPEC = 279,
     FORMAT = 280,
     INVAR = 281,
     TRANS = 282,
     INIT = 283,
     DEFINE = 284,
     IVAR = 285,
     VAR = 286,
     JUSTICE = 287,
     COMPASSION = 288,
     FAIRNESS = 289,
     INVARSPEC = 290,
     IMPLEMENTS = 291,
     OUTPUT = 292,
     INPUT = 293,
     ASSIGN = 294,
     CONSTANT = 295,
     ISA = 296,
     BDD = 297,
     OVER = 298,
     CONS = 299,
     SCALAR = 300,
     OF = 301,
     ARRAY = 302,
     BOOLEAN = 303,
     RRCB = 304,
     LLCB = 305,
     RCB = 306,
     LCB = 307,
     RB = 308,
     LB = 309,
     RP = 310,
     LP = 311,
     SEMI = 312,
     ATLINE = 313,
     TWODOTS = 314,
     EQDEF = 315,
     TRUEEXP = 316,
     FALSEEXP = 317,
     SIGMA = 318,
     SELF = 319,
     APROPOS = 320,
     COLON = 321,
     ESAC = 322,
     CASE = 323,
     IFTHENELSE = 324,
     ELSE = 325,
     THEN = 326,
     IF = 327,
     ECKLWFF = 328,
     COMPWFF = 329,
     CTLWFF = 330,
     LTLWFF = 331,
     SIMPWFF = 332,
     INCONTEXT = 333,
     ATOM = 334,
     NUMBER = 335,
     QUOTE = 336,
     DL_ATOM = 337,
     COMMA = 338,
     IMPLIES = 339,
     IFF = 340,
     XNOR = 341,
     XOR = 342,
     OR = 343,
     AND = 344,
     NOT = 345,
     INTEND = 346,
     DESIRE = 347,
     BELIEVE = 348,
     CKNOW = 349,
     KNOW = 350,
     MMAX = 351,
     MMIN = 352,
     BUNTIL = 353,
     ABG = 354,
     ABF = 355,
     EBG = 356,
     EBF = 357,
     RELEASES = 358,
     TRIGGERED = 359,
     UNTIL = 360,
     SINCE = 361,
     AA = 362,
     EE = 363,
     AG = 364,
     EG = 365,
     AF = 366,
     EF = 367,
     AX = 368,
     EX = 369,
     OP_FUTURE = 370,
     OP_GLOBAL = 371,
     OP_NEXT = 372,
     OP_ONCE = 373,
     OP_HISTORICAL = 374,
     OP_NOTPRECNOT = 375,
     OP_PREC = 376,
     EPATH = 377,
     APATH = 378,
     GE = 379,
     LE = 380,
     GT = 381,
     LT = 382,
     NOTEQUAL = 383,
     EQUAL = 384,
     UNION = 385,
     SETIN = 386,
     MOD = 387,
     MINUS = 388,
     PLUS = 389,
     DIVIDE = 390,
     TIMES = 391,
     UMINUS = 392,
     SMALLINIT = 393,
     NEXT = 394,
     DOT = 395
   };
#endif
/* Tokens.  */
#define CONSTRAINT 258
#define RESET 259
#define EVAL 260
#define STEP 261
#define LET 262
#define GOTO 263
#define MAXU 264
#define MINU 265
#define ABU 266
#define EBU 267
#define AU 268
#define EU 269
#define CONTEXT 270
#define LAMBDA 271
#define MODTYPE 272
#define PROCESS 273
#define MODULE 274
#define ASYNC 275
#define ECKLSPEC 276
#define COMPUTE 277
#define LTLSPEC 278
#define SPEC 279
#define FORMAT 280
#define INVAR 281
#define TRANS 282
#define INIT 283
#define DEFINE 284
#define IVAR 285
#define VAR 286
#define JUSTICE 287
#define COMPASSION 288
#define FAIRNESS 289
#define INVARSPEC 290
#define IMPLEMENTS 291
#define OUTPUT 292
#define INPUT 293
#define ASSIGN 294
#define CONSTANT 295
#define ISA 296
#define BDD 297
#define OVER 298
#define CONS 299
#define SCALAR 300
#define OF 301
#define ARRAY 302
#define BOOLEAN 303
#define RRCB 304
#define LLCB 305
#define RCB 306
#define LCB 307
#define RB 308
#define LB 309
#define RP 310
#define LP 311
#define SEMI 312
#define ATLINE 313
#define TWODOTS 314
#define EQDEF 315
#define TRUEEXP 316
#define FALSEEXP 317
#define SIGMA 318
#define SELF 319
#define APROPOS 320
#define COLON 321
#define ESAC 322
#define CASE 323
#define IFTHENELSE 324
#define ELSE 325
#define THEN 326
#define IF 327
#define ECKLWFF 328
#define COMPWFF 329
#define CTLWFF 330
#define LTLWFF 331
#define SIMPWFF 332
#define INCONTEXT 333
#define ATOM 334
#define NUMBER 335
#define QUOTE 336
#define DL_ATOM 337
#define COMMA 338
#define IMPLIES 339
#define IFF 340
#define XNOR 341
#define XOR 342
#define OR 343
#define AND 344
#define NOT 345
#define INTEND 346
#define DESIRE 347
#define BELIEVE 348
#define CKNOW 349
#define KNOW 350
#define MMAX 351
#define MMIN 352
#define BUNTIL 353
#define ABG 354
#define ABF 355
#define EBG 356
#define EBF 357
#define RELEASES 358
#define TRIGGERED 359
#define UNTIL 360
#define SINCE 361
#define AA 362
#define EE 363
#define AG 364
#define EG 365
#define AF 366
#define EF 367
#define AX 368
#define EX 369
#define OP_FUTURE 370
#define OP_GLOBAL 371
#define OP_NEXT 372
#define OP_ONCE 373
#define OP_HISTORICAL 374
#define OP_NOTPRECNOT 375
#define OP_PREC 376
#define EPATH 377
#define APATH 378
#define GE 379
#define LE 380
#define GT 381
#define LT 382
#define NOTEQUAL 383
#define EQUAL 384
#define UNION 385
#define SETIN 386
#define MOD 387
#define MINUS 388
#define PLUS 389
#define DIVIDE 390
#define TIMES 391
#define UMINUS 392
#define SMALLINIT 393
#define NEXT 394
#define DOT 395




#if ! defined (YYSTYPE) && ! defined (YYSTYPE_IS_DECLARED)
#line 66 "./src/parser/grammar.y"
typedef union YYSTYPE {
  node_ptr node;
} YYSTYPE;
/* Line 1403 of yacc.c.  */
#line 322 "obj/grammar.h"
# define yystype YYSTYPE /* obsolescent; will be withdrawn */
# define YYSTYPE_IS_DECLARED 1
# define YYSTYPE_IS_TRIVIAL 1
#endif

extern YYSTYPE yylval;



