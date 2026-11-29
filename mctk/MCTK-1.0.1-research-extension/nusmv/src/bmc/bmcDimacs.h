/**CHeaderFile*****************************************************************

  FileName    [bmcDimacs.h]

  PackageName [bmc]

  Synopsis    [Public interface for Dimacs dumping functionalities]

  Description []

  SeeAlso     []

  Author      [Roberto Cavada]

  Copyright   [
  This file is part of the ``bmc'' package of NuSMV version 2.
  Copyright (C) 2000-2001 by ITC-irst and University of Trento.

  NuSMV version 2 is free software; you can redistribute it and/or
  modify it under the terms of the GNU Lesser General Public
  License as published by the Free Software Foundation; either
  version 2 of the License, or (at your option) any later version.

  NuSMV version 2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.

  You should have received a copy of the GNU Lesser General Public
  License along with this library; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307  USA.

  For more information of NuSMV see <http://nusmv.irst.itc.it>
  or email to <nusmv-users@irst.itc.it>.
  Please report bugs to <nusmv-users@irst.itc.it>.

  To contact the NuSMV development board, email to <nusmv@irst.itc.it>. ]

******************************************************************************/

#ifndef _BMC_DIMACS_H
#define _BMC_DIMACS_H

#include <stdio.h>
#include "utils.h"

#include "bmcVarsMgr.h"
#include "bmcSat.h"


/*---------------------------------------------------------------------------*/
/* Constant declarations                                                     */
/*---------------------------------------------------------------------------*/

/*---------------------------------------------------------------------------*/
/* Type declarations                                                         */
/*---------------------------------------------------------------------------*/

/*---------------------------------------------------------------------------*/
/* Structure declarations                                                    */
/*---------------------------------------------------------------------------*/

/*---------------------------------------------------------------------------*/
/* Variable declarations                                                     */
/*---------------------------------------------------------------------------*/

/*---------------------------------------------------------------------------*/
/* Macro declarations                                                        */
/*---------------------------------------------------------------------------*/



/**AutomaticStart*************************************************************/

/*---------------------------------------------------------------------------*/
/* Function prototypes                                                       */
/*---------------------------------------------------------------------------*/

EXTERN int Bmc_Dimacs_DumpInvarProblemFilename 
ARGS((const VarsMgr_ptr vars_mgr, 
      const Bmc_Problem_ptr bmcProb,
      const char* filename));

EXTERN int Bmc_Dimacs_DumpProblemFilename 
ARGS((const VarsMgr_ptr vars_mgr, 
      const Bmc_Problem_ptr bmcProb,
      const char* filename,  
      const int k));


EXTERN void Bmc_Dimacs_DumpInvarProblem 
ARGS((const VarsMgr_ptr vars_mgr, 
      const Bmc_Problem_ptr bmcProb, 
      FILE* dimacsfile)); 

EXTERN void Bmc_Dimacs_DumpProblem 
ARGS((const VarsMgr_ptr vars_mgr, 
      const Bmc_Problem_ptr bmcProb, 
      const int k, FILE* dimacsfile)); 

/**AutomaticEnd***************************************************************/

#endif /* _BMC_DIMACS_H */

