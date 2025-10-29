#!/bin/bash
#SBATCH --qos=regular
#SBATCH --nodes=1
#SBATCH --time=00:20:00
#SBATCH --array=21-24
#SBATCH --constraint=cpu
#SBATCH --output='/global/homes/m/mpinon/_sbatch/ELG_mock_%a.log'

source /global/common/software/desi/users/adematti/cosmodesi_environment.sh main

python /global/homes/m/mpinon/HODDIES/HODDIES/generate_ELG_mocks.py $SLURM_ARRAY_TASK_ID