import sys
from HODDIES.hod import HOD

i = int(sys.argv[1])

HOD_obj= HOD(read_Abacus=True, param_file='/global/homes/m/mpinon/HODDIES/HODDIES/parameters_HOD.yaml', simname='AbacusSummit_base_c000_ph0{:02d}'.format(i))
cat_elg = HOD_obj.make_mock_cat(fix_seed=0, tracers='ELG')
cat_elg['ELG'].write('/pscratch/sd/m/mpinon/abacus/AbacusSummit_2Gpc_ELG_z0.800_ph0{:02d}.fits'.format(i))