from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0130",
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
	name= "chr_attach_load_model",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_load_replace_material",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_set_replace_material_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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

    add_function(
	name= "map_obj_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_change",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_clear",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_set_leader",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x1078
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
#original file addr: 0x10a2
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
#original file addr: 0x10bd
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
#original file addr: 0x10e7
    set_current_function("map_obj_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_play_animeclip

    Command("Cmd_map_15", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1111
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
#original file addr: 0x1136
    set_current_function("chr_attach_load_model")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_load_model

    Command("Cmd_characters_48", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x115b
    set_current_function("chr_attach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(74), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_obj

    Command("Cmd_characters_4A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1180
    set_current_function("chr_attach_load_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(194), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_load_replace_material

    Command("Cmd_characters_C2", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a5
    set_current_function("chr_attach_set_replace_material_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(196), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_replace_material_enable

    Command("Cmd_characters_C4", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11ca
    set_current_function("party_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_clear

    Command("Cmd_party_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11e0
    set_current_function("party_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_join

    Command("Cmd_party_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1200
    set_current_function("party_set_leader")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_set_leader

    Command("Cmd_party_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121b
    set_current_function("party_change")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_change

    Command("Cmd_party_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1231
    set_current_function("Init")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12a0
    set_current_function("Reinit")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chrx010', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), 'equ0145', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), 'Up_Point', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), 'equ0145_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr5114', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(-8.819999694824219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(37.769989013671875), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'sit_wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0140', UNDEF(0x0), 'double', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0140_1', UNDEF(0x0), 'long', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0140_2', UNDEF(0x0), 'short', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0150', UNDEF(0x0), 'single', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0150_1', UNDEF(0x0), 'double', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0266', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0005', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0015_S', UNDEF(0x0), 'sword', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0015_G', UNDEF(0x0), 'gun', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0035', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0035_curve', UNDEF(0x0), 'curve', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0070', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0070_01', UNDEF(0x0), 'Buster', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0070_c00', UNDEF(0x0), 'change', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0075', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0075_00', UNDEF(0x0), 'test', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0080', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0080_00', UNDEF(0x0), 'test', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0110', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0110_01', UNDEF(0x0), 'open', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c00', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c01', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c02', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c03', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c04', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c05', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c06', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c07', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c08', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c09', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c20', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c21', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c22', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c23', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c24', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c25', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c26', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0300_c27', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350_01', UNDEF(0x0), 'open_talk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350_c00', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350_c00_01', UNDEF(0x0), 'open_talk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350_c01', UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0350_c01_01', UNDEF(0x0), 'open_talk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0096', UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0096_01', UNDEF(0x0), 'open', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0096_c00', UNDEF(0x0), 'open', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0096_c01', UNDEF(0x0), 'open', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['equ0096_c02', UNDEF(0x0), 'open', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '装備品部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(40000), 'chrx010', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40000), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-1.0), FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_attach_load_model", [INT(40000), INT(0), 'equ0145', INT(0)])
    CallFunction("chr_attach_obj", [INT(40000), INT(0), 'Up_Point', ''])
    CallFunction("chr_attach_load_replace_material", [INT(40000), INT(0), INT(10), 'equ0145_c05'])
    CallFunction("chr_attach_set_replace_material_enable", [INT(40000), INT(0), INT(10), INT(1)])
    CallFunction("chr_create", [INT(40001), 'chr5114', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(-8.819999694824219), FLOAT(0.0), FLOAT(37.769989013671875), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40001), 'sit_wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0140', 'double', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0140_1', 'long', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0140_2', 'short', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0150', 'single', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0150_1', 'double', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0266', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0005', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0015_S', 'sword', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0015_G', 'gun', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0035', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0035_curve', 'curve', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0070', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0070_01', 'Buster', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0070_c00', 'change', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0075', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0075_00', 'test', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0080', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0080_00', 'test', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0110', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0110_01', 'open', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c00', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c01', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c02', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c03', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c04', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c05', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c06', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c07', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c08', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c09', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c20', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c21', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c22', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c23', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c24', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c25', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c26', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0300_c27', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350_01', 'open_talk', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350_c00', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350_c00_01', 'open_talk', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350_c01', 'close', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0350_c01_01', 'open_talk', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0096', 'Base', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0096_01', 'open', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0096_c00', 'open', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0096_c01', 'open', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['equ0096_c02', 'open', INT(0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()