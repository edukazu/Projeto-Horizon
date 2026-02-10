from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e2008b",
	varin= [['lastChr', UNDEF(0x1)],['lastMenuSel', UNDEF(0x0)],['chrNum', UNDEF(0x0)],['chrX', UNDEF(0x0)],['chrY', UNDEF(0x0)],['chrZ', UNDEF(0x0)],['standardX', UNDEF(0x0)],['standardZ', UNDEF(0x0)]],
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
	name= "OnTitleLoad",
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
	name= "TitleEvent",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "begin_async",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_fov",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_arm_ik_target_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_light_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(-1)],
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
	name= "end_async",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_atomosphere_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_blur_level",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_chr",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_voice_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_i",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x18f8
    set_current_function("set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_flag

    Command("Cmd_system_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190e
    set_current_function("wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait

    Command("Cmd_system_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1924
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
#original file addr: 0x194e
    set_current_function("chr_look_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_dir

    Command("Cmd_characters_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1973
    set_current_function("chr_look_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_chr

    Command("Cmd_characters_05", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1993
    set_current_function("camera_lookat")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat

    Command("Cmd_camera_00", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19c2
    set_current_function("camera_rotate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate

    Command("Cmd_camera_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19f1
    set_current_function("camera_distance")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_distance

    Command("Cmd_camera_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a16
    set_current_function("camera_fov")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_fov

    Command("Cmd_camera_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a3b
    set_current_function("sound_set_voice_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_voice_volume

    Command("Cmd_sound_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a5b
    set_current_function("begin_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions begin_async

    Command("Cmd_system_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a71
    set_current_function("end_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions end_async

    Command("Cmd_system_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a7e
    set_current_function("wait_i")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_i

    Command("Cmd_system_1B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a94
    set_current_function("map_set_atomosphere_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(61), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_atomosphere_param

    Command("Cmd_map_3D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ac3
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
#original file addr: 0x1ae8
    set_current_function("chr_load_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_load_animeclip_by_anifunc

    Command("Cmd_characters_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b09
    set_current_function("chr_set_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(56), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_ik_influence

    Command("Cmd_characters_38", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b2e
    set_current_function("chr_set_arm_ik_target_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(57), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_arm_ik_target_pos

    Command("Cmd_characters_39", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b62
    set_current_function("chr_face")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_face

    Command("Cmd_characters_5E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b7d
    set_current_function("chr_set_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_light_rot

    Command("Cmd_characters_63", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ba7
    set_current_function("screen_dof_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_enable

    Command("Cmd_unknown_8_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bbd
    set_current_function("screen_dof_set_blur_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_blur_level

    Command("Cmd_unknown_8_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bdd
    set_current_function("screen_dof_set_focus_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_chr

    Command("Cmd_unknown_8_08", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c16
    set_current_function("screen_dof_set_focus_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_range

    Command("Cmd_unknown_8_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c3b
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", 'タイトルマップです')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c4c
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("set_flag", [INT(12)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c9a
    set_current_function("OnTitleLoad")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr5005_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0004_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5007_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5110_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e01eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'AniEvDeskKatateR', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'AniEvDeskPen3', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'AniEvMaekagamiSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'AniEvKabemotareLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'AniEvDeskPen2', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-35.83099365234375), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19900000095367432), UNDEF(0x0), FLOAT(172.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-35.67698669433594), UNDEF(0x0), FLOAT(0.2659999132156372), UNDEF(0x0), FLOAT(1.3389997482299805), UNDEF(0x0), FLOAT(177.02996826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-35.42298889160156), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.2680000066757202), UNDEF(0x0), FLOAT(123.375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-34.89698791503906), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(1.7170000076293945), UNDEF(0x0), FLOAT(269.3179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-34.13600158691406), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.8689999580383301), UNDEF(0x0), FLOAT(227.54998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-35.13398742675781), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.7099997997283936), UNDEF(0x0), FLOAT(153.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-33.42698669433594), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.8119997978210449), UNDEF(0x0), FLOAT(252.61199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-35.0679931640625), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.38899993896484375), UNDEF(0x0), FLOAT(310.114990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-36.38099670410156), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.03099999576807022), UNDEF(0x0), FLOAT(177.64398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-35.69200134277344), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.35099995136260986), UNDEF(0x0), FLOAT(170.54595947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-36.15599060058594), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.4259999990463257), UNDEF(0x0), FLOAT(180.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-35.83699035644531), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.3109999895095825), UNDEF(0x0), FLOAT(170.54595947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(-36.15599060058594), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.4259999990463257), UNDEF(0x0), FLOAT(180.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(-36.218994140625), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.2969999313354492), UNDEF(0x0), FLOAT(180.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40309), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(40310), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_0#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M_0#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_0#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_0#M_A', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(40310), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_0#M_A', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E[A]#M[0]#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskKatateR', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskPen3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKabemotareLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskPen2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'RightArm', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'RightArm', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-36.25999450683594), UNDEF(0x0), FLOAT(1.059999942779541), UNDEF(0x0), FLOAT(-0.13799995183944702), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.292999267578125), UNDEF(0x0), FLOAT(41.003997802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions OnTitleLoad

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0000_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40303), 'chr5003_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40304), 'chr0002_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40305), 'chr5005_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40306), 'chr0004_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40307), 'chr5007_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40308), 'chr0006', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40309), 'chr5110_c15', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40310), 'chr5120', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40801), 'e09eat21', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40802), 'e01eat01', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40803), 'e09eat24', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40804), 'e09eat24', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40805), 'e09eat24', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40301), 'AniEvDeskKatateR'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40303), 'AniEvDeskPen3'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40304), 'AniEvMaekagamiSitLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40305), 'AniEvTemuneLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40306), 'AniEvWait2Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40307), 'AniEvKabemotareLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40308), 'AniEvUdegumiLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40309), 'AniEvUdegumiFLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40310), 'AniEvDeskPen2'])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-35.83099365234375), FLOAT(0.04999999701976776), FLOAT(0.19900000095367432), FLOAT(172.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-35.67698669433594), FLOAT(0.2659999132156372), FLOAT(1.3389997482299805), FLOAT(177.02996826171875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-35.42298889160156), FLOAT(0.04999999701976776), FLOAT(0.2680000066757202), FLOAT(123.375)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-34.89698791503906), FLOAT(0.04999999701976776), FLOAT(1.7170000076293945), FLOAT(269.3179931640625)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-34.13600158691406), FLOAT(0.04999999701976776), FLOAT(0.8689999580383301), FLOAT(227.54998779296875)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-35.13398742675781), FLOAT(0.04999999701976776), FLOAT(0.7099997997283936), FLOAT(153.06097412109375)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-33.42698669433594), FLOAT(0.04999999701976776), FLOAT(0.8119997978210449), FLOAT(252.61199951171875)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-35.0679931640625), FLOAT(0.04999999701976776), FLOAT(-0.38899993896484375), FLOAT(310.114990234375)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-36.38099670410156), FLOAT(0.04999999701976776), FLOAT(0.03099999576807022), FLOAT(177.64398193359375)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-35.69200134277344), FLOAT(0.8299999237060547), FLOAT(-0.35099995136260986), FLOAT(170.54595947265625)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-36.15599060058594), FLOAT(0.8299999237060547), FLOAT(-0.4259999990463257), FLOAT(180.614990234375)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-35.83699035644531), FLOAT(0.8299999237060547), FLOAT(-0.3109999895095825), FLOAT(170.54595947265625)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(-36.15599060058594), FLOAT(0.8299999237060547), FLOAT(-0.4259999990463257), FLOAT(180.614990234375)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(-36.218994140625), FLOAT(0.8299999237060547), FLOAT(-0.2969999313354492), FLOAT(180.614990234375)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(40301), INT(40309), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(40303), INT(40310), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40303), '#E_0#M_0'])
    CallFunction("chr_look_chr", [INT(40304), INT(40301), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40304), '#E_0#M_0#B_3'])
    CallFunction("chr_look_chr", [INT(40305), INT(40301), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40305), '#E_0#M_0'])
    CallFunction("chr_look_chr", [INT(40306), INT(40301), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40306), '#E_0#M_A'])
    CallFunction("chr_look_chr", [INT(40307), INT(40301), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(40308), INT(40301), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(40309), INT(40310), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40309), '#E_0#M_A'])
    CallFunction("chr_look_dir", [INT(40310), FLOAT(0.0), FLOAT(-20.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(40310), '#E[A]#M[0]#B[7]'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvDeskKatateR', INT(0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvDeskPen3', INT(0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvMaekagamiSitLoop', INT(0)])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvTemuneLoop', INT(0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvWait2Loop', INT(0)])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvKabemotareLoop', INT(0)])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(40309), INT(2), 'AniEvUdegumiFLoop', INT(0)])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEvDeskPen2', INT(0)])
    CallFunction("chr_set_ik_influence", [INT(40301), 'RightArm', FLOAT(1.0), FLOAT(1.0)])
    CallFunction("chr_set_arm_ik_target_pos", [INT(40301), 'RightArm', INT(0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(-36.25999450683594), FLOAT(1.059999942779541), FLOAT(-0.13799995183944702), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.292999267578125), FLOAT(41.003997802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.75), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(35.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2733
    set_current_function("TitleEvent")
    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(285), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-36.65998840332031), UNDEF(0x0), FLOAT(1.2799997329711914), UNDEF(0x0), FLOAT(-0.7960000038146973), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.165998458862305), UNDEF(0x0), FLOAT(59.66999816894531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E[#10s1]#M[#10sH]', UNDEF(0x0)],
    )

#Instructions TitleEvent

    CallFunction("set_flag", [INT(3)])
    CallFunction("chr_set_light_rot", [INT(23), INT(285), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("map_set_atomosphere_param", [FLOAT(2.0), FLOAT(8.0), INT(1), INT(1), INT(0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(3.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [INT(40301), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [INT(40301), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(0.09999999403953552), FLOAT(20.0), FLOAT(0.0), INT(3)])
    CallFunction("camera_lookat", [FLOAT(-36.65998840332031), FLOAT(1.2799997329711914), FLOAT(-0.7960000038146973), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.165998458862305), FLOAT(59.66999816894531), FLOAT(-0.0), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.75), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(35.0), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("wait_i", [FLOAT(30.0)])
    CallFunction("chr_look_dir", [INT(40310), FLOAT(0.0), FLOAT(-5.0), FLOAT(2.0)])
    CallFunction("wait_i", [FLOAT(30.0)])
    CallFunction("chr_face", [INT(40310), '#E[#10s1]#M[#10sH]'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()