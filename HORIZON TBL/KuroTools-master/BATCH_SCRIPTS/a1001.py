from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1001",
	varin= [],
	varout= [],
    )
    add_function(
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x14cc
    set_current_function("chr_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pos

    Command("Cmd_characters_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14f6
    set_current_function("chr_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_flag

    Command("Cmd_characters_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1511
    set_current_function("chr_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_play_animeclip

    Command("Cmd_characters_17", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x153b
    set_current_function("chr_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create

    Command("Cmd_characters_1C", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1560
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1569
    set_current_function("Reinit")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-9.976997375488281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.133995056152344), UNDEF(0x0), FLOAT(179.71197509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0004_c60', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr0006_c60', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'chr5005_c60', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr5007_c60', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'chr0000_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), 'chr5110_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'chr5001_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'chr0002_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'chr0004_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'chr0006_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'chr5003_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'chr5005_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), 'chr5007_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), 'chr5114_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), 'chr5120_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), INT(9), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), 'chr5117_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), 'chr5113_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'chr0111_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'chr0126_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), INT(13), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), 'chr0120_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), 'chr5119_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), 'chr5122_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'chr0125_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'chr0123_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'chr0124_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'chr5112_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'chr5112_c73b', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), 'chr5121_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), INT(21), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), 'chr5327_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'chr0306_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), 'chr5302_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), 'defaul', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'a1001:配置実験場')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-9.976997375488281), FLOAT(-0.0), FLOAT(-18.133995056152344), FLOAT(179.71197509765625)])
    CallFunction("chr_create", [INT(40002), 'chr0004_c60', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40002), INT(-6), INT(0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40002), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40003), 'chr0006_c60', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40003), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40003), INT(-5), INT(0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40003), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40004), 'chr5005_c60', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40004), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40004), INT(-4), INT(0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40004), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40005), 'chr5007_c60', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40005), INT(-3), INT(0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40005), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40010), 'chr0000_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40010), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40010), INT(-1), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40010), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40032), 'chr5110_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40032), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40032), INT(0), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40032), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40026), 'chr5001_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40026), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40026), INT(1), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40026), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40013), 'chr0002_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40013), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40013), INT(2), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40013), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40014), 'chr0004_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40014), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40014), INT(3), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40014), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40017), 'chr0006_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40017), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40017), INT(4), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40017), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40027), 'chr5003_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40027), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40027), INT(5), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40027), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40030), 'chr5005_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40030), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40030), INT(6), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40030), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40031), 'chr5007_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40031), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40031), INT(7), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40031), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40040), 'chr5114_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40040), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40040), INT(8), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40040), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40043), 'chr5120_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40043), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40043), INT(9), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40043), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40041), 'chr5117_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40041), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40041), INT(10), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40041), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40035), 'chr5113_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40035), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40035), INT(11), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40035), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40019), 'chr0111_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40019), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40019), INT(12), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40019), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40024), 'chr0126_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40024), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40024), INT(13), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40024), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40020), 'chr0120_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40020), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40020), INT(14), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40020), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40042), 'chr5119_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40042), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40042), INT(15), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40042), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40045), 'chr5122_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40045), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40045), INT(16), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40045), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40023), 'chr0125_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40023), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40023), INT(17), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40023), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40021), 'chr0123_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40021), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40021), INT(18), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40021), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40022), 'chr0124_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40022), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40022), INT(19), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40022), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40033), 'chr5112_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40033), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40033), INT(20), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40033), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40034), 'chr5112_c73b', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40034), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40034), INT(20), FLOAT(0.0), INT(-10), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40034), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40044), 'chr5121_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40044), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40044), INT(21), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40044), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40047), 'chr5327_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40047), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40047), INT(22), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40047), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40025), 'chr0306_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40025), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40025), INT(23), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40025), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40046), 'chr5302_c73', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40046), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40046), INT(24), FLOAT(0.0), INT(-12), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40046), 'defaul', FLOAT(0.0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()