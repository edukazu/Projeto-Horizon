from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "fishing",
	varin= [['is_disable_fio', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EventCheck",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventExecute",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "HELP_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceFishing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ResultEnd",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ResultSet",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ResultStart",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ShowHelp",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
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
	name= "camera_lookat_chr2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_check_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_turn_to_safety_angle",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_in",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_out",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_count_get",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_check_name",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_is_leader",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "set_global_work",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_help",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_is_help_unlock",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_show_help",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), FLOAT(-1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_wait_button",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1005)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x2e10
    set_current_function("flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions flag

    Command("Cmd_system_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e22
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
#original file addr: 0x2e38
    set_current_function("reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag

    Command("Cmd_system_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e4e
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
#original file addr: 0x2e64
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
#original file addr: 0x2e7f
    set_current_function("chr_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_flag

    Command("Cmd_characters_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e9a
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
#original file addr: 0x2ebf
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
#original file addr: 0x2ee4
    set_current_function("camera_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_wait

    Command("Cmd_camera_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2eff
    set_current_function("fade_in")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_in

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f24
    set_current_function("fade_out")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_out

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f49
    set_current_function("fade_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_wait

    Command("Cmd_unknown_1_event_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f5f
    set_current_function("mes_message_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_message_close

    Command("Cmd_text_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f7a
    set_current_function("wait_prompt")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions wait_prompt

    Command("Cmd_text_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f87
    set_current_function("sound_play_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se

    Command("Cmd_sound_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2fc0
    set_current_function("set_global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_global_work

    Command("Cmd_system_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2fdb
    set_current_function("map_check_name")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_check_name

    Command("Cmd_map_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2fed
    set_current_function("chr_check_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_check_flag

    Command("Cmd_characters_1F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3004
    set_current_function("chr_look_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(66), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_camera

    Command("Cmd_characters_42", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3024
    set_current_function("chr_is_exist")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_exist

    Command("Cmd_characters_97", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3036
    set_current_function("chr_turn_to_safety_angle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(187), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_safety_angle

    Command("Cmd_characters_BB", [INT(1), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3075
    set_current_function("party_is_leader")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_leader

    Command("Cmd_party_0B", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x308c
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30c5
    set_current_function("camera_rotate_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate_chr

    Command("Cmd_camera_11", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30f9
    set_current_function("EVENT_NEXT")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_NEXT

    CallFunctionFromAnotherScript("system", "OnEventNext", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x311d
    set_current_function("mes_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_close_wait

    Command("Cmd_text_09", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3133
    set_current_function("sound_play_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice

    Command("Cmd_sound_20", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3167
    set_current_function("item_count_get")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_count_get

    Command("Cmd_unknown_6_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3179
    set_current_function("ui_wait_button")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_wait_button

    Command("Cmd_ui_0B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x319e
    set_current_function("ui_show_help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_show_help

    Command("Cmd_ui_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31be
    set_current_function("ui_close_help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

#Instructions ui_close_help

    Command("Cmd_ui_17", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31cb
    set_current_function("ui_is_help_unlock")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_is_help_unlock

    Command("Cmd_Auto_Fix_23_39", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31dd
    set_current_function("HELP_SHOW")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions HELP_SHOW

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_0", isfalse(LoadResult(0)))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_0")

    JumpWhenFalse("Loc_1", and_(LoadVar("PARAM_0"), INT(16)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_3")])
    AssignVar("VAR_4", LoadResult(0))
    AssignVar("VAR_5", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_2")])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_5", equal(LoadVar("PARAM_1"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_1")

    JumpWhenFalse("Loc_2", isfalse(and_(LoadVar("PARAM_0"), INT(1))))
    CallFunction("sound_play_se", [INT(40460), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])

    Label("Loc_2")

    JumpWhenFalse("Loc_3", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_3")

    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("flag", [INT(3)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_4", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("set_flag", [INT(3)])

    Label("Loc_4")

    CallFunction("ui_show_help", [LoadVar("PARAM_3"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])
    JumpWhenFalse("Loc_5", LoadVar("PARAM_2"))
    CallFunction("ui_show_help", [LoadVar("PARAM_2"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", LoadVar("PARAM_1"))
    CallFunction("ui_show_help", [LoadVar("PARAM_1"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_6")

    CallFunction("ui_close_help", [])
    JumpWhenFalse("Loc_7", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", LoadVar("VAR_4"))
    CallFunction("set_flag", [INT(3)])
    JUMP('Loc_9')

    Label("Loc_8")

    CallFunction("reset_flag", [INT(3)])

    Label("Loc_9")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3521
    set_current_function("ResultSet")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(193), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.3429999351501465), UNDEF(0x0), FLOAT(1.3979997634887695), UNDEF(0x0), FLOAT(0.45299994945526123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(2.125), UNDEF(0x0), FLOAT(202.5419921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions ResultSet

    CallFunction("set_global_work", [INT(193), FLOAT(50.0)])
    CallFunction("chr_turn_to_safety_angle", [INT(65533), FLOAT(1.0), FLOAT(5.0), INT(0), INT(0), INT(0), INT(0), INT(3)])
    CallFunction("camera_lookat_chr2", [INT(65533), '', FLOAT(0.3429999351501465), FLOAT(1.3979997634887695), FLOAT(0.45299994945526123), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(2.125), FLOAT(202.5419921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_camera", [INT(65533), FLOAT(0.5), INT(-1)])
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    CallFunction("chr_is_exist", [INT(64)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("party_is_leader", [INT(4), INT(-1)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("chr_check_flag", [INT(64), INT(1)])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    CallFunction("chr_set_flag", [INT(64), INT(1)])

    Label("Loc_10")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3731
    set_current_function("ResultStart")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.7149999141693115), UNDEF(0x0), FLOAT(1.3979997634887695), UNDEF(0x0), FLOAT(0.3679999113082886), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(2.125), UNDEF(0x0), FLOAT(192.83294677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions ResultStart

    CallFunction("camera_lookat_chr2", [INT(65533), '', FLOAT(0.7149999141693115), FLOAT(1.3979997634887695), FLOAT(0.3679999113082886), INT(1), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(2.125), FLOAT(192.83294677734375), FLOAT(-0.0), INT(1), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_look_camera", [INT(65533), FLOAT(0.0), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37fd
    set_current_function("ResultEnd")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(193), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

#Instructions ResultEnd

    JumpWhenFalse("Loc_11", Load32(0))
    CallFunction("chr_reset_flag", [INT(64), INT(1)])

    Label("Loc_11")

    CallFunction("set_global_work", [INT(193), FLOAT(1.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3852
    set_current_function("EventCheck")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(32258), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(32264), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(34786), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = ['t4000', UNDEF(0x0)],
    )

#Instructions EventCheck

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_0"), INT(2079)))
    CallFunction("flag", [INT(32258)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32264)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(34786)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("map_check_name", ['t4000'])
    JumpWhenFalse("Loc_12", LoadResult(0))
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_12")

    AssignVar("VAR_1", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38f2
    set_current_function("EventExecute")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(32258), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(32264), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(34786), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(7606), UNDEF(0x0)],
    )

#Instructions EventExecute

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_0"), INT(2079)))
    CallFunction("flag", [INT(32258)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32264)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(34786)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("EVENT_NEXT", [INT(7606), INT(0)])

    Label("Loc_13")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3983
    set_current_function("ShowHelp")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(18807), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(29045), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Localize pontos de pesca usando <C0><s40><I912><s30><C2>busca de shard<C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(29045), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(51), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(52), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(29046), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Você pode mudar o tipo de <C2>isca<C1> com <C0><s40><I1016><I1017><s30><C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(29046), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(51), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(52), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(29046), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Você pode mudar o tipo de <C2>isca<C1> com <C0><s40><I1016><I1017><s30><C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(29046), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(35218), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(35218), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(35219), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(35219), UNDEF(0x0)],
    )

#Instructions ShowHelp

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("flag", [INT(18807)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(29045)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Localize pontos de pesca usando <C0><s40><I912><s30><C2>busca de shard<C1>.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("set_flag", [INT(29045)])
    CallFunction("item_count_get", [INT(51)])
    AssignVar("VAR_1", greaterthan(LoadResult(0), INT(0)))
    CallFunction("item_count_get", [INT(52)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), greaterthan(LoadResult(0), INT(0))))
    CallFunction("flag", [INT(29046)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    Command("Cmd_text_08", [INT(65535), '<C1>Você pode mudar o tipo de <C2>isca<C1> com <C0><s40><I1016><I1017><s30><C1>.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("set_flag", [INT(29046)])

    Label("Loc_16")

    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_15")

    CallFunction("item_count_get", [INT(51)])
    AssignVar("VAR_1", greaterthan(LoadResult(0), INT(0)))
    CallFunction("item_count_get", [INT(52)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), greaterthan(LoadResult(0), INT(0))))
    CallFunction("flag", [INT(29046)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Você pode mudar o tipo de <C2>isca<C1> com <C0><s40><I1016><I1017><s30><C1>.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("set_flag", [INT(29046)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_17")

    JUMP('Loc_18')

    Label("Loc_14")

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("flag", [INT(35218)])
    JumpWhenFalse("Loc_20", isfalse(LoadResult(0)))
    CallFunction("HELP_SHOW", [INT(108), INT(0), INT(0), INT(2)])
    CallFunction("set_flag", [INT(35218)])

    Label("Loc_20")

    JUMP('Loc_18')

    Label("Loc_19")

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("flag", [INT(35219)])
    JumpWhenFalse("Loc_18", isfalse(LoadResult(0)))
    CallFunction("HELP_SHOW", [INT(109), INT(0), INT(0), INT(2)])
    CallFunction("set_flag", [INT(35219)])

    Label("Loc_18")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e80
    set_current_function("PlayVoiceFishing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20033), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20035), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20036), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20036), UNDEF(0x0), INT(20037), UNDEF(0x0), INT(20038), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20037), UNDEF(0x0), INT(20039), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20038), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20039), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20041), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20110), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20112), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20113), UNDEF(0x0), INT(20114), UNDEF(0x0), INT(20115), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20114), UNDEF(0x0), INT(20116), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20115), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20116), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20118), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20180), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20183), UNDEF(0x0), INT(20184), UNDEF(0x0), INT(20185), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20184), UNDEF(0x0), INT(20186), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20185), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20186), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20188), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20240), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20242), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20243), UNDEF(0x0), INT(20244), UNDEF(0x0), INT(20245), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20244), UNDEF(0x0), INT(20246), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20245), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20246), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20248), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20300), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20302), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20303), UNDEF(0x0), INT(20304), UNDEF(0x0), INT(20305), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20304), UNDEF(0x0), INT(20306), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20305), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20306), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20308), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20360), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20362), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20363), UNDEF(0x0), INT(20364), UNDEF(0x0), INT(20365), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20364), UNDEF(0x0), INT(20366), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20365), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20366), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20368), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20420), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20422), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20423), UNDEF(0x0), INT(20424), UNDEF(0x0), INT(20425), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20424), UNDEF(0x0), INT(20426), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20425), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20426), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20428), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20480), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20482), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20483), UNDEF(0x0), INT(20484), UNDEF(0x0), INT(20485), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20484), UNDEF(0x0), INT(20486), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20485), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20486), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20488), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20540), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20542), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20543), UNDEF(0x0), INT(20544), UNDEF(0x0), INT(20545), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20544), UNDEF(0x0), INT(20546), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20545), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20546), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20548), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20610), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20612), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20613), UNDEF(0x0), INT(20614), UNDEF(0x0), INT(20615), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20614), UNDEF(0x0), INT(20616), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20615), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20616), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20618), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20680), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20682), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20683), UNDEF(0x0), INT(20684), UNDEF(0x0), INT(20685), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20684), UNDEF(0x0), INT(20686), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20685), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20686), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20688), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20739), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20741), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20742), UNDEF(0x0), INT(20743), UNDEF(0x0), INT(20744), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20743), UNDEF(0x0), INT(20745), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20744), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20745), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20747), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20786), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20788), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20789), UNDEF(0x0), INT(20790), UNDEF(0x0), INT(20791), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20790), UNDEF(0x0), INT(20792), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20791), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20792), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20794), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20856), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20858), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20859), UNDEF(0x0), INT(20860), UNDEF(0x0), INT(20861), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20860), UNDEF(0x0), INT(20862), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20861), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20862), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20864), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20916), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20918), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20919), UNDEF(0x0), INT(20920), UNDEF(0x0), INT(20921), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20920), UNDEF(0x0), INT(20922), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20921), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20922), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20924), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20966), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20968), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20969), UNDEF(0x0), INT(20970), UNDEF(0x0), INT(20971), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(20970), UNDEF(0x0), INT(20972), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20971), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20972), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(20974), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21018), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21020), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21021), UNDEF(0x0), INT(21022), UNDEF(0x0), INT(21023), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21022), UNDEF(0x0), INT(21024), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21023), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21024), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21026), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21088), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21090), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21091), UNDEF(0x0), INT(21092), UNDEF(0x0), INT(21093), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21092), UNDEF(0x0), INT(21094), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21093), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21094), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21096), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21138), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21140), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21141), UNDEF(0x0), INT(21142), UNDEF(0x0), INT(21143), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21142), UNDEF(0x0), INT(21144), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21143), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21144), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21146), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21188), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21190), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21191), UNDEF(0x0), INT(21192), UNDEF(0x0), INT(21193), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21192), UNDEF(0x0), INT(21194), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21193), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21194), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21196), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21248), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21250), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21251), UNDEF(0x0), INT(21252), UNDEF(0x0), INT(21253), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21252), UNDEF(0x0), INT(21254), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21253), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21254), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21256), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21288), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21290), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21291), UNDEF(0x0), INT(21292), UNDEF(0x0), INT(21293), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21292), UNDEF(0x0), INT(21294), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21293), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21294), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21296), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21328), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21330), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21331), UNDEF(0x0), INT(21332), UNDEF(0x0), INT(21333), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21332), UNDEF(0x0), INT(21334), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21333), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21334), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21336), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21368), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21370), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21371), UNDEF(0x0), INT(21372), UNDEF(0x0), INT(21373), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(21372), UNDEF(0x0), INT(21374), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21373), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21374), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21376), UNDEF(0x0)],
    )

#Instructions PlayVoiceFishing

    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [LoadVar("PARAM_3"), INT(2), 'DefaultFace'])

    Label("Loc_21")

    AssignVar("VAR_6", LoadVar("PARAM_3"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_22", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_23", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_24", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_25", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_26", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_27", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_28", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_29", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_30", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_31", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_32", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_33", equal(LoadResult(0), INT(159)))
    JumpWhenTrue("Loc_34", equal(LoadResult(0), INT(20)))
    JumpWhenTrue("Loc_35", equal(LoadResult(0), INT(21)))
    JumpWhenTrue("Loc_36", equal(LoadResult(0), INT(63)))
    JumpWhenTrue("Loc_37", equal(LoadResult(0), INT(22)))
    JumpWhenTrue("Loc_38", equal(LoadResult(0), INT(23)))
    JumpWhenTrue("Loc_39", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_40", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_41", equal(LoadResult(0), INT(24)))
    JumpWhenTrue("Loc_42", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_43", equal(LoadResult(0), INT(62)))
    JumpWhenTrue("Loc_44", equal(LoadResult(0), INT(151)))
    JumpWhenTrue("Loc_45", equal(LoadResult(0), INT(152)))
    JUMP('Loc_46')

    Label("Loc_22")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_47", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_48", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_49", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_50", equal(LoadResult(0), INT(3)))
    JUMP('Loc_51')

    Label("Loc_47")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20033), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_51')

    Label("Loc_48")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20035), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_51')

    Label("Loc_49")

    JumpWhenFalse("Loc_52", equal(LoadVar("PARAM_1"), INT(2077)))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20036), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_51')

    Label("Loc_52")

    JumpWhenFalse("Loc_53", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_53")

    JumpWhenFalse("Loc_54", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_54")

    JumpWhenFalse("Loc_55", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_56", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20036), INT(20037), INT(20038)])
    JUMP('Loc_57')

    Label("Loc_56")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20037), INT(20039)])

    Label("Loc_57")

    JUMP('Loc_58')

    Label("Loc_55")

    JumpWhenFalse("Loc_59", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20038), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_58')

    Label("Loc_59")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20039), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_58")

    JUMP('Loc_51')

    Label("Loc_50")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20041), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_51')

    Label("Loc_51")

    JUMP('Loc_46')

    Label("Loc_23")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_60", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_61", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_62", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_63", equal(LoadResult(0), INT(3)))
    JUMP('Loc_64')

    Label("Loc_60")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20110), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_64')

    Label("Loc_61")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20112), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_64')

    Label("Loc_62")

    JumpWhenFalse("Loc_65", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_65")

    JumpWhenFalse("Loc_66", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_66")

    JumpWhenFalse("Loc_67", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_68", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20113), INT(20114), INT(20115)])
    JUMP('Loc_69')

    Label("Loc_68")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20114), INT(20116)])

    Label("Loc_69")

    JUMP('Loc_70')

    Label("Loc_67")

    JumpWhenFalse("Loc_71", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20115), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_70')

    Label("Loc_71")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20116), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_70")

    JUMP('Loc_64')

    Label("Loc_63")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20118), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_64')

    Label("Loc_64")

    JUMP('Loc_46')

    Label("Loc_24")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_72", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_73", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_74", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_75", equal(LoadResult(0), INT(3)))
    JUMP('Loc_76')

    Label("Loc_72")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20180), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_76')

    Label("Loc_73")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20182), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_76')

    Label("Loc_74")

    JumpWhenFalse("Loc_77", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_77")

    JumpWhenFalse("Loc_78", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_78")

    JumpWhenFalse("Loc_79", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_80", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20183), INT(20184), INT(20185)])
    JUMP('Loc_81')

    Label("Loc_80")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20184), INT(20186)])

    Label("Loc_81")

    JUMP('Loc_82')

    Label("Loc_79")

    JumpWhenFalse("Loc_83", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20185), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_82')

    Label("Loc_83")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20186), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_82")

    JUMP('Loc_76')

    Label("Loc_75")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20188), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_76')

    Label("Loc_76")

    JUMP('Loc_46')

    Label("Loc_25")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_84", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_85", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_86", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_87", equal(LoadResult(0), INT(3)))
    JUMP('Loc_88')

    Label("Loc_84")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20240), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_88')

    Label("Loc_85")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20242), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_88')

    Label("Loc_86")

    JumpWhenFalse("Loc_89", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_89")

    JumpWhenFalse("Loc_90", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_90")

    JumpWhenFalse("Loc_91", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_92", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20243), INT(20244), INT(20245)])
    JUMP('Loc_93')

    Label("Loc_92")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20244), INT(20246)])

    Label("Loc_93")

    JUMP('Loc_94')

    Label("Loc_91")

    JumpWhenFalse("Loc_95", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20245), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_94')

    Label("Loc_95")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20246), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_94")

    JUMP('Loc_88')

    Label("Loc_87")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20248), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_88')

    Label("Loc_88")

    JUMP('Loc_46')

    Label("Loc_26")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_96", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_97", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_98", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_99", equal(LoadResult(0), INT(3)))
    JUMP('Loc_100')

    Label("Loc_96")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20300), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_100')

    Label("Loc_97")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20302), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_100')

    Label("Loc_98")

    JumpWhenFalse("Loc_101", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_101")

    JumpWhenFalse("Loc_102", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_102")

    JumpWhenFalse("Loc_103", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_104", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20303), INT(20304), INT(20305)])
    JUMP('Loc_105')

    Label("Loc_104")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20304), INT(20306)])

    Label("Loc_105")

    JUMP('Loc_106')

    Label("Loc_103")

    JumpWhenFalse("Loc_107", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20305), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_106')

    Label("Loc_107")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20306), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_106")

    JUMP('Loc_100')

    Label("Loc_99")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20308), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_100')

    Label("Loc_100")

    JUMP('Loc_46')

    Label("Loc_27")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_108", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_109", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_110", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_111", equal(LoadResult(0), INT(3)))
    JUMP('Loc_112')

    Label("Loc_108")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20360), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_112')

    Label("Loc_109")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20362), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_112')

    Label("Loc_110")

    JumpWhenFalse("Loc_113", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_113")

    JumpWhenFalse("Loc_114", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_114")

    JumpWhenFalse("Loc_115", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_116", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20363), INT(20364), INT(20365)])
    JUMP('Loc_117')

    Label("Loc_116")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20364), INT(20366)])

    Label("Loc_117")

    JUMP('Loc_118')

    Label("Loc_115")

    JumpWhenFalse("Loc_119", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20365), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_118')

    Label("Loc_119")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20366), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_118")

    JUMP('Loc_112')

    Label("Loc_111")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20368), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_112')

    Label("Loc_112")

    JUMP('Loc_46')

    Label("Loc_28")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_120", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_121", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_122", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_123", equal(LoadResult(0), INT(3)))
    JUMP('Loc_124')

    Label("Loc_120")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20420), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_124')

    Label("Loc_121")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20422), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_124')

    Label("Loc_122")

    JumpWhenFalse("Loc_125", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_125")

    JumpWhenFalse("Loc_126", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_126")

    JumpWhenFalse("Loc_127", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_128", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20423), INT(20424), INT(20425)])
    JUMP('Loc_129')

    Label("Loc_128")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20424), INT(20426)])

    Label("Loc_129")

    JUMP('Loc_130')

    Label("Loc_127")

    JumpWhenFalse("Loc_131", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20425), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_130')

    Label("Loc_131")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20426), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_130")

    JUMP('Loc_124')

    Label("Loc_123")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20428), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_124')

    Label("Loc_124")

    JUMP('Loc_46')

    Label("Loc_29")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_132", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_133", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_134", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_135", equal(LoadResult(0), INT(3)))
    JUMP('Loc_136')

    Label("Loc_132")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20480), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_136')

    Label("Loc_133")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20482), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_136')

    Label("Loc_134")

    JumpWhenFalse("Loc_137", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_137")

    JumpWhenFalse("Loc_138", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_138")

    JumpWhenFalse("Loc_139", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_140", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20483), INT(20484), INT(20485)])
    JUMP('Loc_141')

    Label("Loc_140")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20484), INT(20486)])

    Label("Loc_141")

    JUMP('Loc_142')

    Label("Loc_139")

    JumpWhenFalse("Loc_143", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20485), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_142')

    Label("Loc_143")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20486), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_142")

    JUMP('Loc_136')

    Label("Loc_135")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20488), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_136')

    Label("Loc_136")

    JUMP('Loc_46')

    Label("Loc_30")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_144", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_145", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_146", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_147", equal(LoadResult(0), INT(3)))
    JUMP('Loc_148')

    Label("Loc_144")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20540), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_148')

    Label("Loc_145")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20542), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_148')

    Label("Loc_146")

    JumpWhenFalse("Loc_149", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_149")

    JumpWhenFalse("Loc_150", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_150")

    JumpWhenFalse("Loc_151", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_152", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20543), INT(20544), INT(20545)])
    JUMP('Loc_153')

    Label("Loc_152")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20544), INT(20546)])

    Label("Loc_153")

    JUMP('Loc_154')

    Label("Loc_151")

    JumpWhenFalse("Loc_155", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20545), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_154')

    Label("Loc_155")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20546), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_154")

    JUMP('Loc_148')

    Label("Loc_147")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20548), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_148')

    Label("Loc_148")

    JUMP('Loc_46')

    Label("Loc_31")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_156", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_157", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_158", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_159", equal(LoadResult(0), INT(3)))
    JUMP('Loc_160')

    Label("Loc_156")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20610), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_160')

    Label("Loc_157")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20612), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_160')

    Label("Loc_158")

    JumpWhenFalse("Loc_161", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_161")

    JumpWhenFalse("Loc_162", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_162")

    JumpWhenFalse("Loc_163", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_164", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20613), INT(20614), INT(20615)])
    JUMP('Loc_165')

    Label("Loc_164")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20614), INT(20616)])

    Label("Loc_165")

    JUMP('Loc_166')

    Label("Loc_163")

    JumpWhenFalse("Loc_167", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20615), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_166')

    Label("Loc_167")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20616), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_166")

    JUMP('Loc_160')

    Label("Loc_159")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20618), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_160')

    Label("Loc_160")

    JUMP('Loc_46')

    Label("Loc_32")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_168", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_169", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_170", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_171", equal(LoadResult(0), INT(3)))
    JUMP('Loc_172')

    Label("Loc_168")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20680), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_172')

    Label("Loc_169")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20682), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_172')

    Label("Loc_170")

    JumpWhenFalse("Loc_173", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_173")

    JumpWhenFalse("Loc_174", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_174")

    JumpWhenFalse("Loc_175", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_176", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20683), INT(20684), INT(20685)])
    JUMP('Loc_177')

    Label("Loc_176")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20684), INT(20686)])

    Label("Loc_177")

    JUMP('Loc_178')

    Label("Loc_175")

    JumpWhenFalse("Loc_179", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20685), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_178')

    Label("Loc_179")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20686), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_178")

    JUMP('Loc_172')

    Label("Loc_171")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20688), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_172')

    Label("Loc_172")

    JUMP('Loc_46')

    Label("Loc_33")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_180", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_181", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_182", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_183", equal(LoadResult(0), INT(3)))
    JUMP('Loc_184')

    Label("Loc_180")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20739), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_184')

    Label("Loc_181")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20741), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_184')

    Label("Loc_182")

    JumpWhenFalse("Loc_185", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_185")

    JumpWhenFalse("Loc_186", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_186")

    JumpWhenFalse("Loc_187", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_188", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20742), INT(20743), INT(20744)])
    JUMP('Loc_189')

    Label("Loc_188")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20743), INT(20745)])

    Label("Loc_189")

    JUMP('Loc_190')

    Label("Loc_187")

    JumpWhenFalse("Loc_191", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20744), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_190')

    Label("Loc_191")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20745), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_190")

    JUMP('Loc_184')

    Label("Loc_183")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20747), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_184')

    Label("Loc_184")

    JUMP('Loc_46')

    Label("Loc_34")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_192", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_193", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_194", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_195", equal(LoadResult(0), INT(3)))
    JUMP('Loc_196')

    Label("Loc_192")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20786), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_196')

    Label("Loc_193")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20788), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_196')

    Label("Loc_194")

    JumpWhenFalse("Loc_197", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_197")

    JumpWhenFalse("Loc_198", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_198")

    JumpWhenFalse("Loc_199", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_200", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20789), INT(20790), INT(20791)])
    JUMP('Loc_201')

    Label("Loc_200")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20790), INT(20792)])

    Label("Loc_201")

    JUMP('Loc_202')

    Label("Loc_199")

    JumpWhenFalse("Loc_203", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20791), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_202')

    Label("Loc_203")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20792), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_202")

    JUMP('Loc_196')

    Label("Loc_195")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20794), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_196')

    Label("Loc_196")

    JUMP('Loc_46')

    Label("Loc_35")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_204", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_205", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_206", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_207", equal(LoadResult(0), INT(3)))
    JUMP('Loc_208')

    Label("Loc_204")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20856), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_208')

    Label("Loc_205")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20858), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_208')

    Label("Loc_206")

    JumpWhenFalse("Loc_209", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_209")

    JumpWhenFalse("Loc_210", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_210")

    JumpWhenFalse("Loc_211", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_212", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20859), INT(20860), INT(20861)])
    JUMP('Loc_213')

    Label("Loc_212")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20860), INT(20862)])

    Label("Loc_213")

    JUMP('Loc_214')

    Label("Loc_211")

    JumpWhenFalse("Loc_215", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20861), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_214')

    Label("Loc_215")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20862), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_214")

    JUMP('Loc_208')

    Label("Loc_207")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20864), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_208')

    Label("Loc_208")

    JUMP('Loc_46')

    Label("Loc_36")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_216", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_217", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_218", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_219", equal(LoadResult(0), INT(3)))
    JUMP('Loc_220')

    Label("Loc_216")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20916), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_220')

    Label("Loc_217")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20918), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_220')

    Label("Loc_218")

    JumpWhenFalse("Loc_221", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_221")

    JumpWhenFalse("Loc_222", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_222")

    JumpWhenFalse("Loc_223", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_224", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20919), INT(20920), INT(20921)])
    JUMP('Loc_225')

    Label("Loc_224")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20920), INT(20922)])

    Label("Loc_225")

    JUMP('Loc_226')

    Label("Loc_223")

    JumpWhenFalse("Loc_227", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20921), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_226')

    Label("Loc_227")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20922), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_226")

    JUMP('Loc_220')

    Label("Loc_219")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20924), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_220')

    Label("Loc_220")

    JUMP('Loc_46')

    Label("Loc_37")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_228", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_229", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_230", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_231", equal(LoadResult(0), INT(3)))
    JUMP('Loc_232')

    Label("Loc_228")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20966), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_232')

    Label("Loc_229")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20968), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_232')

    Label("Loc_230")

    JumpWhenFalse("Loc_233", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_233")

    JumpWhenFalse("Loc_234", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_234")

    JumpWhenFalse("Loc_235", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_236", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20969), INT(20970), INT(20971)])
    JUMP('Loc_237')

    Label("Loc_236")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(20970), INT(20972)])

    Label("Loc_237")

    JUMP('Loc_238')

    Label("Loc_235")

    JumpWhenFalse("Loc_239", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20971), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_238')

    Label("Loc_239")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20972), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_238")

    JUMP('Loc_232')

    Label("Loc_231")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(20974), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_232')

    Label("Loc_232")

    JUMP('Loc_46')

    Label("Loc_38")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_240", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_241", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_242", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_243", equal(LoadResult(0), INT(3)))
    JUMP('Loc_244')

    Label("Loc_240")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21018), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_244')

    Label("Loc_241")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21020), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_244')

    Label("Loc_242")

    JumpWhenFalse("Loc_245", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_245")

    JumpWhenFalse("Loc_246", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_246")

    JumpWhenFalse("Loc_247", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_248", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21021), INT(21022), INT(21023)])
    JUMP('Loc_249')

    Label("Loc_248")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21022), INT(21024)])

    Label("Loc_249")

    JUMP('Loc_250')

    Label("Loc_247")

    JumpWhenFalse("Loc_251", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21023), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_250')

    Label("Loc_251")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21024), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_250")

    JUMP('Loc_244')

    Label("Loc_243")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21026), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_244')

    Label("Loc_244")

    JUMP('Loc_46')

    Label("Loc_39")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_252", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_253", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_254", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_255", equal(LoadResult(0), INT(3)))
    JUMP('Loc_256')

    Label("Loc_252")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21088), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_256')

    Label("Loc_253")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21090), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_256')

    Label("Loc_254")

    JumpWhenFalse("Loc_257", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_257")

    JumpWhenFalse("Loc_258", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_258")

    JumpWhenFalse("Loc_259", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_260", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21091), INT(21092), INT(21093)])
    JUMP('Loc_261')

    Label("Loc_260")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21092), INT(21094)])

    Label("Loc_261")

    JUMP('Loc_262')

    Label("Loc_259")

    JumpWhenFalse("Loc_263", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21093), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_262')

    Label("Loc_263")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21094), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_262")

    JUMP('Loc_256')

    Label("Loc_255")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21096), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_256')

    Label("Loc_256")

    JUMP('Loc_46')

    Label("Loc_40")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_264", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_265", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_266", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_267", equal(LoadResult(0), INT(3)))
    JUMP('Loc_268')

    Label("Loc_264")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21138), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_268')

    Label("Loc_265")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21140), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_268')

    Label("Loc_266")

    JumpWhenFalse("Loc_269", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_269")

    JumpWhenFalse("Loc_270", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_270")

    JumpWhenFalse("Loc_271", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_272", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21141), INT(21142), INT(21143)])
    JUMP('Loc_273')

    Label("Loc_272")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21142), INT(21144)])

    Label("Loc_273")

    JUMP('Loc_274')

    Label("Loc_271")

    JumpWhenFalse("Loc_275", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21143), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_274')

    Label("Loc_275")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21144), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_274")

    JUMP('Loc_268')

    Label("Loc_267")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21146), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_268')

    Label("Loc_268")

    JUMP('Loc_46')

    Label("Loc_41")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_277", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_278", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_279", equal(LoadResult(0), INT(3)))
    JUMP('Loc_280')

    Label("Loc_276")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21188), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_280')

    Label("Loc_277")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21190), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_280')

    Label("Loc_278")

    JumpWhenFalse("Loc_281", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_281")

    JumpWhenFalse("Loc_282", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_282")

    JumpWhenFalse("Loc_283", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_284", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21191), INT(21192), INT(21193)])
    JUMP('Loc_285')

    Label("Loc_284")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21192), INT(21194)])

    Label("Loc_285")

    JUMP('Loc_286')

    Label("Loc_283")

    JumpWhenFalse("Loc_287", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21193), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_286')

    Label("Loc_287")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21194), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_286")

    JUMP('Loc_280')

    Label("Loc_279")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21196), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_280')

    Label("Loc_280")

    JUMP('Loc_46')

    Label("Loc_42")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_288", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_289", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_290", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_291", equal(LoadResult(0), INT(3)))
    JUMP('Loc_292')

    Label("Loc_288")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21248), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_292')

    Label("Loc_289")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21250), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_292')

    Label("Loc_290")

    JumpWhenFalse("Loc_293", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_293")

    JumpWhenFalse("Loc_294", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_294")

    JumpWhenFalse("Loc_295", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_296", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21251), INT(21252), INT(21253)])
    JUMP('Loc_297')

    Label("Loc_296")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21252), INT(21254)])

    Label("Loc_297")

    JUMP('Loc_298')

    Label("Loc_295")

    JumpWhenFalse("Loc_299", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21253), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_298')

    Label("Loc_299")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21254), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_298")

    JUMP('Loc_292')

    Label("Loc_291")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21256), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_292')

    Label("Loc_292")

    JUMP('Loc_46')

    Label("Loc_43")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_300", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_301", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_302", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_303", equal(LoadResult(0), INT(3)))
    JUMP('Loc_304')

    Label("Loc_300")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21288), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_304')

    Label("Loc_301")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21290), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_304')

    Label("Loc_302")

    JumpWhenFalse("Loc_305", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_305")

    JumpWhenFalse("Loc_306", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_306")

    JumpWhenFalse("Loc_307", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_308", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21291), INT(21292), INT(21293)])
    JUMP('Loc_309')

    Label("Loc_308")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21292), INT(21294)])

    Label("Loc_309")

    JUMP('Loc_310')

    Label("Loc_307")

    JumpWhenFalse("Loc_311", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21293), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_310')

    Label("Loc_311")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21294), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_310")

    JUMP('Loc_304')

    Label("Loc_303")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21296), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_304')

    Label("Loc_304")

    JUMP('Loc_46')

    Label("Loc_44")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_312", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_313", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_314", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_315", equal(LoadResult(0), INT(3)))
    JUMP('Loc_316')

    Label("Loc_312")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21328), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_316')

    Label("Loc_313")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21330), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_316')

    Label("Loc_314")

    JumpWhenFalse("Loc_317", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_317")

    JumpWhenFalse("Loc_318", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_318")

    JumpWhenFalse("Loc_319", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_320", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21331), INT(21332), INT(21333)])
    JUMP('Loc_321')

    Label("Loc_320")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21332), INT(21334)])

    Label("Loc_321")

    JUMP('Loc_322')

    Label("Loc_319")

    JumpWhenFalse("Loc_323", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21333), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_322')

    Label("Loc_323")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21334), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_322")

    JUMP('Loc_316')

    Label("Loc_315")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21336), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_316')

    Label("Loc_316")

    JUMP('Loc_46')

    Label("Loc_45")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_324", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_325", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_326", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_327", equal(LoadResult(0), INT(3)))
    JUMP('Loc_328')

    Label("Loc_324")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21368), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_328')

    Label("Loc_325")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21370), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_328')

    Label("Loc_326")

    JumpWhenFalse("Loc_329", or3(or3(or3(or3(or3(or3(or3(or3(equal(LoadVar("PARAM_1"), INT(2052)), equal(LoadVar("PARAM_1"), INT(2061))), equal(LoadVar("PARAM_1"), INT(2064))), equal(LoadVar("PARAM_1"), INT(2067))), equal(LoadVar("PARAM_1"), INT(2068))), equal(LoadVar("PARAM_1"), INT(2070))), equal(LoadVar("PARAM_1"), INT(2075))), equal(LoadVar("PARAM_1"), INT(2076))), equal(LoadVar("PARAM_1"), INT(2077))))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")

    Label("Loc_329")

    JumpWhenFalse("Loc_330", greaterthan(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_330")

    JumpWhenFalse("Loc_331", LoadVar("VAR_4"))
    JumpWhenFalse("Loc_332", LoadVar("VAR_5"))
    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21371), INT(21372), INT(21373)])
    JUMP('Loc_333')

    Label("Loc_332")

    Command("Cmd_sound_22", [LoadVar("PARAM_3"), INT(21372), INT(21374)])

    Label("Loc_333")

    JUMP('Loc_334')

    Label("Loc_331")

    JumpWhenFalse("Loc_335", LoadVar("VAR_5"))
    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21373), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_334')

    Label("Loc_335")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21374), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_334")

    JUMP('Loc_328')

    Label("Loc_327")

    CallFunction("sound_play_voice", [LoadVar("PARAM_3"), INT(21376), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_328')

    Label("Loc_328")

    JUMP('Loc_46')

    Label("Loc_46")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()