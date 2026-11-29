#include <stdio.h>
#include <stdlib.h> 
#include <string.h>

int number; //the number of agent(s)
FILE *fp_src, *fp;

void smv_key_definition()
{
	for(int i=1;i<=number;i++){
		fprintf(fp, "  key_%d_%d : boolean;\n", i, (i % number) + 1 );
	}
}

void smv_agent_definition()
{
	for(int i=1;i<=number;i++){
		fprintf(fp, "  c%d : DC_protocol(\n", i);
		
		//left key
		fprintf(fp, "\t\tkey_%d_%d,\n", ((i-1)>=1)?i-1:number, i);
		
		//right key
		fprintf(fp, "\t\tkey_%d_%d,\n", i, ((i+1)<=number)?i+1:1);
			
		for(int j=1;j<=number;j++){
			if(j==i) continue;
			fprintf(fp, "\t\tc%d.said,\n", j, j);
		}
		fseek(fp,-2, 1); //left move 2 chars from current position
		fprintf(fp, " );\n");
	}
}

void mck_conflict()
{
	fprintf(fp, "(");
	fprintf(fp, "(C1.slot /\\ C2.slot)");

	for(int i=1;i<=number;i++)
		for(int j=1;j<=number;j++)
		{
			if((i==1 && j==2) || (i>=j)) continue;
			fprintf(fp, " \\/ (C%d.slot /\\ C%d.slot)", i, j);
		}

	fprintf(fp, ")");
}

void mck_key_definition()
{
	for(int i=1;i<=number;i++){
		fprintf(fp, "key_%d_%d : Bool[2]\n", i, (i % number) + 1 );
	}
}

void mck_agent_definition()
{
	for(int i=1;i<=number;i++)
	{
		fprintf(fp, "agent C%d \"dc_agent_protocol\" (", i);
		
		//left key
		fprintf(fp, "key_%d_%d, ", ((i-1)>=1)?i-1:number, i);
		
		//right key and said
		fprintf(fp, "key_%d_%d, said1, said2)\n", i, ((i+1)<=number)?i+1:1);	
	}
}


//-------------------------------------------------------
//main function
//-------------------------------------------------------
int main(int argc, char *argv[])
{
char *fname_src; //templet file name
char *fname;  //target file name
char c;

if (argc<=2) {printf("Usage: ./dc_gencode templet_file_name agent_number\n"); return(1);}

fname_src = argv[1];
number=atoi(argv[2]);
if(number<3) {printf("The number of agents (%d) is too small!\n", number); return(1);}
if(number>1000) {printf("The number of agents (%d) is too large!\n", number); return(1);}
printf("The number of agents is %d\n",number);

if((fp_src=fopen(fname_src,"rt"))==NULL)
{
	printf("Cannot open templet file!\n");
	return(1);
}
rewind(fp_src);

if(fname_src[strlen(fname_src)-1]=='k') //fname_src=*.mck
	fname = "test.mck";
else //fname_src=*.smv
	fname = "test.smv";

if((fp=fopen(fname,"wt+"))==NULL)
{
	printf("Cannot open target file!\n");
	return(1);
}
rewind(fp);

c=fgetc(fp_src);
while (c!=EOF)
{
	if(c=='$')
	{
		//--------------------------------------------------------
		//find the responding char '$'
		//--------------------------------------------------------
		char ts[61];
		int i;
		for (i=0; i<60 && !feof(fp_src); i++)
		{
			ts[i]=fgetc(fp_src);
			if (ts[i]=='$')	{ts[i]=0;	break;}
		}
		
		//--------------------------------------------------------
		//doesn't find the responding char $ 
		//--------------------------------------------------------
		if (i>=60) { 
			//if cannot find the responding char '$', then copy ts to target file
			ts[60]=0;
			fprintf(fp, "$%s", ts);
		} else if (feof(fp_src)) { //i<60
			printf("ERROR: '$' disappeared!\n");
		}
				
		if(strcmp(fname_src, "dc_templet.smv")==0)
		{
			//--------------------------------------------------------
			// for file dc_templet.smv
			//--------------------------------------------------------
			if (strcmp(ts, "AGENT NUMBER")==0) 
			{
				fprintf(fp, "%d", number);
			} 
			else if (strcmp(ts, "KEY DEFINITION")==0) 
			{
				smv_key_definition();
			} 
			else if (strcmp(ts, "AGENT DEFINITION")==0) 
			{
				smv_agent_definition();
			} 
			else if (strcmp(ts, "NSA_PAID")==0) 
			{
				fprintf(fp, "(!c1.paid");
				for(int j=2;j<=number;j++) fprintf(fp, " & !c%d.paid",j);
				fprintf(fp, ")");
			} 
			else if (strcmp(ts, "ATMOSTONE_PAID")==0) 
			{
				fprintf(fp, "(c1.paid");
				for(int j=2;j<=number;j++) fprintf(fp, " + c%d.paid",j);
				fprintf(fp, ") <= 1;");
			} 
			else if (strcmp(ts, "ALL_KEYS_NO_CHANGE")==0) 
			{
				fprintf(fp, "  next(key_%d_%d)=key_%d_%d ", 1, (1 % number) + 1, 1, (1 % number) + 1 );
				for(int i=2;i<=number;i++)
					fprintf(fp, "&\n  next(key_%d_%d)=key_%d_%d ", i, (i % number) + 1, i, (i % number) + 1 );
				fprintf(fp, ";\n");
			} 
			else if (strcmp(ts, "ONE_PAID_WITHOUT_C1")==0)
			{
				fprintf(fp, "c2.paid");
				for(int j=3;j<=number;j++) fprintf(fp, " | c%d.paid",j);
			} 
			else if (strcmp(ts, "C1_NKNOW_WHOPAID")==0) 
			{
				fprintf(fp, "!(c1 K c2.paid)");
				for(int j=3;j<=number;j++) fprintf(fp, " & !(c1 K c%d.paid)",j);
			} 
			else if (strcmp(ts, "OBSPRM_SAID")==0)
			{
				for(int j=1;j<number;j++) fprintf(fp, "  ObsPrm_said%d,\n",j,j);
	  		fseek(fp,-2, 1); //left move 2 chars from current position
		  	//fprintf(fp, "");
			} 
		}
		else if(strcmp(fname_src, "dc_templet.mck")==0)
		{
			//--------------------------------------------------------
			// for file herbivore_templet_1slot.mck
			//--------------------------------------------------------
			if (strcmp(ts, "AGENT NUMBER")==0) 
			{
				fprintf(fp, "%d", number);
			} 
			else if (strcmp(ts, "CONFLICT")==0) 
			{
				mck_conflict();
			} 
			else if (strcmp(ts, "KEY DEFINITION")==0) 
			{
				mck_key_definition();
			} 
			else if (strcmp(ts, "AGENT DEFINITION")==0) 
			{
				mck_agent_definition();
			} 
			else if (strcmp(ts, "XOR SLOT")==0) 
			{
				fprintf(fp, "(C1.slot");
				for(int j=2;j<=number;j++) fprintf(fp, " xor C%d.slot",j);
				fprintf(fp, ")");
			}
			else if (strcmp(ts, "XOR SAID2")==0) 
			{
				fprintf(fp, "(said2[0]");
				for(int j=1;j<number;j++) fprintf(fp, " xor said2[%d]",j);
				fprintf(fp, ")");
			}
			else if (strcmp(ts, "XOR SLOT AND MESSAGE WITHOUT C1")==0) 
			{
				fprintf(fp, "((C2.slot /\\ C2.message)");
				for(int j=3;j<=number;j++) fprintf(fp, " xor (C%d.slot /\\ C%d.message)",j,j);
				fprintf(fp, ")");
			}
			else if (strcmp(ts, "ANY SLOT IMPLY MESSAGE WITHOUT C1")==0) 
			{
				fprintf(fp, "((C2.slot => C2.message)");
				for(int j=3;j<=number;j++) fprintf(fp, " /\\ (C%d.slot => C%d.message)",j,j);
				fprintf(fp, ")");
			}


		
		
		}
	} 
	else 
	{	
  	fputc(c,fp);
  }
  c=fgetc(fp_src);
}

fclose(fp);
fclose(fp_src);
printf("File %s created.\n", fname);
//printf("Usage: \"#./dc_gencode dc_templet 10\" will create test.smv with 10 agents.\n");
return(0);
}



