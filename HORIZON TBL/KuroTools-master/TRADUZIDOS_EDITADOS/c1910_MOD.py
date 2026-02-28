from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "c1910",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_NO",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SHOW",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_TEN",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_BEGIN",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LPST_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJECT_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_FACE",
	input_args  = [UNDEF(0xa)],
	output_args = ['#E_0#M_0#B_0'],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_01_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QuestAddSP",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "Tbox_SET",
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
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_stop",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)],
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
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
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
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_skip_enable",
	input_args  = [],
	output_args = [],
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
	name= "fade_wait_capture",
	input_args  = [],
	output_args = [],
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
	name= "global_work",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_pos",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_rot",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_wait_delay_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_alignment_select",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_alignment_select_item",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x872c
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
#original file addr: 0x873e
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
#original file addr: 0x8754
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
#original file addr: 0x876a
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
#original file addr: 0x8794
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
#original file addr: 0x87af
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
#original file addr: 0x87ca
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
#original file addr: 0x87ef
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
#original file addr: 0x880f
    set_current_function("chr_look_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_reset

    Command("Cmd_characters_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x882a
    set_current_function("chr_move_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to

    Command("Cmd_characters_09", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x885e
    set_current_function("chr_wait_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_move

    Command("Cmd_characters_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8874
    set_current_function("chr_stop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_move

    Command("Cmd_characters_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x888f
    set_current_function("chr_turn_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to

    Command("Cmd_characters_0E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x88b9
    set_current_function("chr_turn_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_chr

    Command("Cmd_characters_0F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x88e3
    set_current_function("chr_wait_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn

    Command("Cmd_characters_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x88f9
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
#original file addr: 0x8923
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
#original file addr: 0x8952
    set_current_function("camera_eye")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_eye

    Command("Cmd_camera_01", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8981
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
#original file addr: 0x89b0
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
#original file addr: 0x89d5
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
#original file addr: 0x89fa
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
#original file addr: 0x8a15
    set_current_function("camera_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_stop

    Command("Cmd_camera_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8a2b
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
#original file addr: 0x8a50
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
#original file addr: 0x8a75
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
#original file addr: 0x8a8b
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
#original file addr: 0x8a98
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
#original file addr: 0x8ad1
    set_current_function("sound_stop_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_se

    Command("Cmd_sound_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8aec
    set_current_function("global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions global_work

    Command("Cmd_system_0C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8afe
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
#original file addr: 0x8b19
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
#original file addr: 0x8b2f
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
#original file addr: 0x8b3c
    set_current_function("map_obj_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_pos

    Command("Cmd_map_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8b61
    set_current_function("map_obj_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_rot

    Command("Cmd_map_26", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8b86
    set_current_function("map_wait_delay_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(80), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_wait_delay_load

    Command("Cmd_map_50", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8ba1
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
#original file addr: 0x8bc6
    set_current_function("chr_stop_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(69), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_turn

    Command("Cmd_characters_45", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8bdc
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
#original file addr: 0x8bf7
    set_current_function("chr_set_display_name")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(120), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_display_name

    Command("Cmd_characters_78", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c12
    set_current_function("chr_create_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_joint_controller

    Command("Cmd_characters_81", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c2d
    set_current_function("chr_set_joint_scl")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_scl

    Command("Cmd_characters_85", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c66
    set_current_function("chr_show_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(137), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_show_emotion

    Command("Cmd_characters_89", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c9a
    set_current_function("EMO_TEN")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8cd9
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d18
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
#original file addr: 0x8d2a
    set_current_function("party_is_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_join

    Command("Cmd_party_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d41
    set_current_function("camera_set_calc_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_calc_mode

    Command("Cmd_camera_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d5c
    set_current_function("camera_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_vibrate

    Command("Cmd_camera_17", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d9a
    set_current_function("EVENT_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_BEGIN

    CallFunctionFromAnotherScript("system", "OnEventBegin", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8db9
    set_current_function("EVENT_FINALIZE")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventFinalize', UNDEF(0x0)],
    )

#Instructions EVENT_FINALIZE

    CallFunctionFromAnotherScript("system", "OnEventFinalize", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8dd1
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
#original file addr: 0x8df5
    set_current_function("event_skip_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

#Instructions event_skip_enable

    Command("Cmd_event_1A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e02
    set_current_function("event_entry_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_entry_chr

    Command("Cmd_event_1D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e22
    set_current_function("fade_wait_capture")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions fade_wait_capture

    Command("Cmd_unknown_1_event_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e2f
    set_current_function("mes_subtitle_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_subtitle_close_wait

    Command("Cmd_text_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e45
    set_current_function("sound_stop_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_bgm

    Command("Cmd_sound_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e60
    set_current_function("SOUND_PLAY_BGM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'sound.PlayBGM', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SOUND_PLAY_BGM

    Command("Cmd_system_03", [INT(65535), LoadVar("PARAM_0"), 'sound.PlayBGM', LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8ea0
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
#original file addr: 0x8eb6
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
#original file addr: 0x8ed6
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
#original file addr: 0x8efb
    set_current_function("ui_open_alignment_select")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_alignment_select

    Command("Cmd_ui_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8f12
    set_current_function("ui_set_alignment_select_item")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_alignment_select_item

    Command("Cmd_ui_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8f2d
    set_current_function("CROSS_FADE")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CROSS_FADE

    CallFunction("fade_in", [LoadVar("PARAM_0"), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8f6d
    set_current_function("DOF_ON")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_0", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_1")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x901b
    set_current_function("CHR_HEAD_YES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headyes', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_YES

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headyes', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9051
    set_current_function("CHR_HEAD_NO")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headno', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_NO

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headno', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9087
    set_current_function("PARTY_FACE")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_3", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_4", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_5", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_6", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_7", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_9", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_11", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_18", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_20", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_21", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_22", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_23", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_24", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_25", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_26", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_27", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_28", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_29", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_30", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_31", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_32", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_33", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_34", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_35", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_36", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_37", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_37")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9c62
    set_current_function("CHR_SHOW")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_SHOW

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ca1
    set_current_function("CHR_ERASE")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_ERASE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ce0
    set_current_function("QuestAddSP")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnQuestAddSP', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestAddSP

    CallFunctionFromAnotherScript("system", "OnQuestAddSP", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d04
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d0d
    set_current_function("Reinit")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunction("Tbox_SET", [])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d52
    set_current_function("LPST_setting")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_38", LoadResult(0))

    Label("Loc_38")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d77
    set_current_function("OBJECT_setting")
#Instructions OBJECT_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d80
    set_current_function("Tbox_SET")
#Instructions Tbox_SET

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d89
    set_current_function("QSV212_04_01")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(7366), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5079998970031738), UNDEF(0x0), FLOAT(1.1949996948242188), UNDEF(0x0), FLOAT(0.7860000133514404), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.50899887084961), UNDEF(0x0), FLOAT(179.88897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.883998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0711b', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.9579999446868896), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.665999412536621), UNDEF(0x0), FLOAT(175.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-1.9010000228881836), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.5689992904663086), UNDEF(0x0), FLOAT(175.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.2609999179840088), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.2159996032714844), UNDEF(0x0), FLOAT(179.91998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.7029998302459717), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.040998458862305), UNDEF(0x0), FLOAT(175.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.2529997825622559), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.6619997024536133), UNDEF(0x0), FLOAT(175.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.30199992656707764), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.2629995346069336), UNDEF(0x0), FLOAT(179.90899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-2.0769996643066406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.4639997482299805), UNDEF(0x0), FLOAT(175.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.595998764038086), UNDEF(0x0), FLOAT(177.3909912109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[J]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.9629998207092285), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.0229997634887695), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-1.9069995880126953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.925999641418457), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.7089998722076416), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.3979997634887695), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.27799999713897705), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.675999641418457), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.2579998970031738), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0190000534057617), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2869999408721924), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.6510000228881836), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-2.0819997787475586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.821000099182129), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11910), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(0.8229999542236328), UNDEF(0x0), FLOAT(0.8559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4989995956420898), UNDEF(0x0), FLOAT(0.9229998588562012), UNDEF(0x0), FLOAT(4.60099983215332), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.13499999046325684), UNDEF(0x0), FLOAT(1.3799996376037598), UNDEF(0x0), FLOAT(-0.046999990940093994), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.15199995040893555), UNDEF(0x0), FLOAT(1.1949996948242188), UNDEF(0x0), FLOAT(-6.941999435424805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.642997741699219), UNDEF(0x0), FLOAT(-89.91497802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7609999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(1.1949996948242188), UNDEF(0x0), FLOAT(-7.039999008178711), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(4018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Tower Staff Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[A]#M_8#B_0>', UNDEF(0x0), '*muttering* ...is...near...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[A]#M_8#B_0>', UNDEF(0x0), '...guide...everyone...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.620999813079834), UNDEF(0x0), FLOAT(0.8199999332427979), UNDEF(0x0), FLOAT(-5.145999908447266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.963996887207031), UNDEF(0x0), FLOAT(-23.704994201660156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.744999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5049998760223389), UNDEF(0x0), FLOAT(0.8199999332427979), UNDEF(0x0), FLOAT(-5.092998504638672), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.963996887207031), UNDEF(0x0), FLOAT(-23.704994201660156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.744999885559082), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.20099997520446777), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.743999481201172), UNDEF(0x0), FLOAT(181.5169677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.38100004196167), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.1399993896484375), UNDEF(0x0), FLOAT(179.89996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-2.0319995880126953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.743999481201172), UNDEF(0x0), FLOAT(179.89898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[J]#M[223322223322332233222222332233223322]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Ya think he's the culprit?", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[J]#M[223322223322332233222222332233223322]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>...Maybe. He's acting a bit odd.", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[J]#M[223322223322332233222222332233223322]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>You're right. How did he not notice all of us entering", UNDEF(0x0), INT(10), UNDEF(0x0), 'the room?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1419997215270996), UNDEF(0x0), FLOAT(1.5329999923706055), UNDEF(0x0), FLOAT(1.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.544998168945312), UNDEF(0x0), FLOAT(-49.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8509998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.1479997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.988999843597412), UNDEF(0x0), FLOAT(179.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.7739999294281006), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.4169998168945312), UNDEF(0x0), FLOAT(179.9859619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'The source is that terminal there. I think we need to', UNDEF(0x0), INT(10), UNDEF(0x0), 'shut it down right away, no matter what.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>A bracer would logically interrogate the man about', UNDEF(0x0), INT(10), UNDEF(0x0), 'the situation first...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), "(Well, what's the move here...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3269999027252197), UNDEF(0x0), FLOAT(1.2279996871948242), UNDEF(0x0), FLOAT(-4.956998825073242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.37399673461914), UNDEF(0x0), FLOAT(-164.16595458984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.870999336242676), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.06899997591972351), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.743000030517578), UNDEF(0x0), FLOAT(179.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-1.0989999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.2629995346069336), UNDEF(0x0), FLOAT(179.98199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.6949999332427979), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.436999797821045), UNDEF(0x0), FLOAT(181.5169677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.12199997901916504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.7639999389648438), UNDEF(0x0), FLOAT(179.9859619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.48500001430511475), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.0409998893737793), UNDEF(0x0), FLOAT(179.89996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.2379999160766602), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.4689998626708984), UNDEF(0x0), FLOAT(181.208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.1359996795654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.436999797821045), UNDEF(0x0), FLOAT(179.89898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.07400000095367432), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.0419998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-1.0989999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.7899999618530273), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.6949999332427979), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.9639997482299805), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.12199997901916504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.2909998893737793), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.48500001430511475), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.5679998397827148), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.2379999160766602), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.995999813079834), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.1359996795654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.9639997482299805), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Hey, you. What're you doing with that terminal?", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[K]#M_2#B_0>', UNDEF(0x0), '<KR>...Who are you?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), '<KR>This is holy ground. Nuisances must disappear!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.06999999284744263), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.9689998626708984), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41028), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41107), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11100000143051147), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(-5.156999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.932998657226562), UNDEF(0x0), FLOAT(-15.444999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6889996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20399999618530273), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(-5.129999160766602), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.932998657226562), UNDEF(0x0), FLOAT(-15.444999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6889996528625488), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.08899998664855957), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.802000045776367), UNDEF(0x0), FLOAT(180.61395263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-3.344999313354492), UNDEF(0x0), FLOAT(203.00299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.015999995172023773), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.0970001220703125), UNDEF(0x0), FLOAT(317.9119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[9]#M[F]#B_0>', UNDEF(0x0), '<KR>Guh...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>Weren't we gonna talk to him?", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>That was legitimate self-defense.', UNDEF(0x0), INT(10), UNDEF(0x0), '...Perhaps my original plan was too naïve.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M[2]#B_0>', UNDEF(0x0), '<K>(But something about this is...)', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Let's investigate the terminal while we have the", UNDEF(0x0), INT(10), UNDEF(0x0), 'chance.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "I'll make this quick.", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.23100000619888306), UNDEF(0x0), FLOAT(1.3259997367858887), UNDEF(0x0), FLOAT(-6.39900016784668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.722000122070312), UNDEF(0x0), FLOAT(-171.125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8550000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-4.796998977661133), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.836999893188477), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11100000143051147), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(-5.156999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.932998657226562), UNDEF(0x0), FLOAT(-15.444999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6889996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20399999618530273), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(-5.129999160766602), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.932998657226562), UNDEF(0x0), FLOAT(-15.444999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6889996528625488), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.08100000023841858), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.4519996643066406), UNDEF(0x0), FLOAT(179.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-1.0989999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.9369993209838867), UNDEF(0x0), FLOAT(179.98199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.6949999332427979), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.1110000610351562), UNDEF(0x0), FLOAT(181.5169677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.12199997901916504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.4379997253417969), UNDEF(0x0), FLOAT(179.9859619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.48500001430511475), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.7149996757507324), UNDEF(0x0), FLOAT(179.89996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.9519996643066406), UNDEF(0x0), FLOAT(202.8349609375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.1359996795654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.1110000610351562), UNDEF(0x0), FLOAT(179.89898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-0.02799999713897705), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.88599967956543), UNDEF(0x0), FLOAT(174.156982421875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41028), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41107), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[9]#M[F]#B_0>', UNDEF(0x0), '<KR>Guh...?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>*sigh* Shoot first and ask questions later, huh?', UNDEF(0x0), INT(10), UNDEF(0x0), "Though maybe we didn't have a choice.", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Considerin' the circumstances, yeah. Let's hurry and", UNDEF(0x0), INT(10), UNDEF(0x0), 'get a good look at this terminal.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6059999465942383), UNDEF(0x0), FLOAT(0.34200000762939453), UNDEF(0x0), FLOAT(-0.5950000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.660999298095703), UNDEF(0x0), FLOAT(-165.968994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0199995040893555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2259998321533203), UNDEF(0x0), FLOAT(0.34200000762939453), UNDEF(0x0), FLOAT(-0.5230000019073486), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.660999298095703), UNDEF(0x0), FLOAT(-165.968994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0199995040893555), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(3.38700008392334), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.0199999809265137), UNDEF(0x0), FLOAT(271.9329833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.312999963760376), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-6.566999435424805), UNDEF(0x0), FLOAT(179.99798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.12699997425079346), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.822999954223633), UNDEF(0x0), FLOAT(180.61395263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.27300000190734863), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.864999771118164), UNDEF(0x0), FLOAT(179.9969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.8539998531341553), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.918998718261719), UNDEF(0x0), FLOAT(180.25), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.743000030517578), UNDEF(0x0), FLOAT(179.98297119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.21599996089935303), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-3.0209999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.684999465942383), UNDEF(0x0), FLOAT(188.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.9609999656677246), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.059999465942383), UNDEF(0x0), FLOAT(179.98297119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = ['g06isu02', UNDEF(0x0), FLOAT(-1.1499996185302734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-6.006999969482422), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = ['g06isu02', UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(36.12799072265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), "<K>I'm seeing a history of hacking into street monitors", UNDEF(0x0), INT(10), UNDEF(0x0), "using the tower's orbal network...", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Just as we thought. It seems they were using this to', UNDEF(0x0), INT(10), UNDEF(0x0), 'insert the subliminal images remotely.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10999998450279236), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(-6.218999862670898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.940999984741211), UNDEF(0x0), FLOAT(-16.797996520996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.238999366760254), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(-6.177999496459961), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.940999984741211), UNDEF(0x0), FLOAT(-16.797996520996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.238999366760254), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.05399999022483826), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.822999954223633), UNDEF(0x0), FLOAT(180.61395263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.864999771118164), UNDEF(0x0), FLOAT(189.88299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-4.918998718261719), UNDEF(0x0), FLOAT(189.38995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-5.743000030517578), UNDEF(0x0), FLOAT(160.69195556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.684999465942383), UNDEF(0x0), FLOAT(195.73797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6189999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.956998825073242), UNDEF(0x0), FLOAT(153.71099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Can we stop it?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'About that... It appears to have complex security', UNDEF(0x0), INT(10), UNDEF(0x0), 'measures in place utilizing orbal locks.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "It may be difficult to shut it down by force. And it's", UNDEF(0x0), INT(10), UNDEF(0x0), 'possible that one wrong move could result in the loss', UNDEF(0x0), INT(10), UNDEF(0x0), 'of stored information...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Then perhaps this is a job for Mare?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Yeah, we might be able to get through with holo core', UNDEF(0x0), INT(10), UNDEF(0x0), 'hacking.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4779999256134033), UNDEF(0x0), FLOAT(0.9010000228881836), UNDEF(0x0), FLOAT(-7.231998443603516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.01599884033203), UNDEF(0x0), FLOAT(-147.50994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.677999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.822999954223633), UNDEF(0x0), FLOAT(180.61395263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.6029999256134033), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.529998779296875), UNDEF(0x0), FLOAT(160.69195556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-4.918998718261719), UNDEF(0x0), FLOAT(211.93695068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.8309998512268066), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.410999298095703), UNDEF(0x0), FLOAT(179.99798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(57.64599609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.171998977661133), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>It's all yours, Van!", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Right, then—let's get down to it!", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV212_04_01

    CallFunction("EVENT_BEGIN", [INT(7366)])
    CallFunction("camera_lookat", [FLOAT(-0.5079998970031738), FLOAT(1.1949996948242188), FLOAT(0.7860000133514404), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.50899887084961), FLOAT(179.88897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.883998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_39", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")

    Label("Loc_39")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_40", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(5))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")

    Label("Loc_40")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_41", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(10))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_41")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0711b', '', INT(0)])
    JumpWhenFalse("Loc_42", LoadVar("VAR_0"))
    CallFunction("chr_create", [INT(3), '', '', INT(0)])

    Label("Loc_42")

    JumpWhenFalse("Loc_43", LoadVar("VAR_1"))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_43")

    JumpWhenFalse("Loc_44", LoadVar("VAR_2"))
    CallFunction("chr_create", [INT(10), '', '', INT(0)])

    Label("Loc_44")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    JumpWhenFalse("Loc_45", LoadVar("VAR_0"))
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])

    Label("Loc_45")

    JumpWhenFalse("Loc_46", LoadVar("VAR_1"))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", LoadVar("VAR_2"))
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])

    Label("Loc_47")

    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.9579999446868896), FLOAT(-0.0), FLOAT(2.665999412536621), FLOAT(175.6739501953125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-1.9010000228881836), FLOAT(-0.0), FLOAT(2.5689992904663086), FLOAT(175.6739501953125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-0.2609999179840088), FLOAT(0.0), FLOAT(3.2159996032714844), FLOAT(179.91998291015625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-0.7029998302459717), FLOAT(-0.0), FLOAT(4.040998458862305), FLOAT(175.6739501953125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-1.2529997825622559), FLOAT(0.0), FLOAT(3.6619997024536133), FLOAT(175.6739501953125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.30199992656707764), FLOAT(0.0), FLOAT(3.2629995346069336), FLOAT(179.90899658203125)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-2.0769996643066406), FLOAT(0.0), FLOAT(3.4639997482299805), FLOAT(175.6739501953125)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-0.01499999687075615), FLOAT(0.0), FLOAT(-6.595998764038086), FLOAT(177.3909912109375)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvDeskBanLoop', FLOAT(0.0)])
    CallFunction("chr_face", [INT(40301), '#E[J]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [LoadVar("VAR_3"), INT(40301), INT(0)])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(20.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.9629998207092285), FLOAT(-0.0), FLOAT(2.0229997634887695), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-1.9069995880126953), FLOAT(-0.0), FLOAT(1.925999641418457), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-0.7089998722076416), FLOAT(-0.0), FLOAT(3.3979997634887695), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-0.27799999713897705), FLOAT(0.0), FLOAT(2.675999641418457), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-1.2579998970031738), FLOAT(0.0), FLOAT(3.0190000534057617), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(11), FLOAT(0.2869999408721924), FLOAT(0.0), FLOAT(2.6510000228881836), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [LoadVar("VAR_3"), FLOAT(-2.0819997787475586), FLOAT(0.0), FLOAT(2.821000099182129), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("DOF_ON", [FLOAT(30.0), INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11910)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.550999641418457), FLOAT(0.8229999542236328), FLOAT(0.8559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.4989995956420898), FLOAT(0.9229998588562012), FLOAT(4.60099983215332), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.13499999046325684), FLOAT(1.3799996376037598), FLOAT(-0.046999990940093994), INT(3), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [LoadVar("VAR_3"), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.15199995040893555), FLOAT(1.1949996948242188), FLOAT(-6.941999435424805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.642997741699219), FLOAT(-89.91497802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7609999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.15099996328353882), FLOAT(1.1949996948242188), FLOAT(-7.039999008178711), INT(20), INT(3), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(4018), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("chr_set_display_name", [INT(40301), 'Funcionário da Torre'])
    Command("Cmd_text_06", [INT(40301), '<#E[A]#M_8#B_0>', '*resmungando* ...está...perto...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40301), '<#E[A]#M_8#B_0>', '...guiar...todos...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.620999813079834), FLOAT(0.8199999332427979), FLOAT(-5.145999908447266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.963996887207031), FLOAT(-23.704994201660156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.744999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5049998760223389), FLOAT(0.8199999332427979), FLOAT(-5.092998504638672), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.963996887207031), FLOAT(-23.704994201660156), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.744999885559082), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-0.20099997520446777), FLOAT(-0.0), FLOAT(2.743999481201172), FLOAT(181.5169677734375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-1.38100004196167), FLOAT(0.0), FLOAT(3.1399993896484375), FLOAT(179.89996337890625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-2.0319995880126953), FLOAT(0.0), FLOAT(2.743999481201172), FLOAT(179.89898681640625)])
    CallFunction("chr_face", [INT(40301), '#E[J]#M[223322223322332233222222332233223322]#B_0'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', '<K>Cê acha que ele é o culpado?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(40301), '#E[J]#M[223322223322332233222222332233223322]#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>...Talvez. Ele tá agindo de um jeito meio estranho.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(40301), '#E[J]#M[223322223322332233222222332233223322]#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', '<K>Tem razão. Como ele não percebeu todos nós entrando', INT(10), 'na sala?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.1419997215270996), FLOAT(1.5329999923706055), FLOAT(1.9499998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.544998168945312), FLOAT(-49.10198974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8509998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-1.1479997634887695), FLOAT(0.0), FLOAT(1.988999843597412), FLOAT(179.906982421875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-0.7739999294281006), FLOAT(0.0), FLOAT(3.4169998168945312), FLOAT(179.9859619140625)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneLook'])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'A fonte é aquele terminal ali. Acho que precisamos', INT(10), 'desligá-lo agora mesmo, custe o que custar.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_0#B_0>', '<K>Um bracer logicamente interrogaria o homem sobre', INT(10), 'a situação primeiro...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', '(Bom, qual é a jogada aqui...?)'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSV212_04_01_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_48", equal(LoadResult(0), INT(0)))
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.3269999027252197), FLOAT(1.2279996871948242), FLOAT(-4.956998825073242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.37399673461914), FLOAT(-164.16595458984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.870999336242676), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.06899997591972351), FLOAT(0.0), FLOAT(-2.743000030517578), FLOAT(179.906982421875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-1.0989999771118164), FLOAT(-0.0), FLOAT(-2.2629995346069336), FLOAT(179.98199462890625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.6949999332427979), FLOAT(-0.0), FLOAT(-1.436999797821045), FLOAT(181.5169677734375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.12199997901916504), FLOAT(0.0), FLOAT(-0.7639999389648438), FLOAT(179.9859619140625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.48500001430511475), FLOAT(-0.0), FLOAT(-1.0409998893737793), FLOAT(179.89996337890625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.2379999160766602), FLOAT(0.0), FLOAT(-1.4689998626708984), FLOAT(181.208984375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-1.1359996795654297), FLOAT(0.0), FLOAT(-1.436999797821045), FLOAT(179.89898681640625)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.07400000095367432), FLOAT(0.0), FLOAT(-3.0419998168945312), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-1.0989999771118164), FLOAT(-0.0), FLOAT(-2.7899999618530273), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(2), FLOAT(0.6949999332427979), FLOAT(-0.0), FLOAT(-1.9639997482299805), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.12199997901916504), FLOAT(0.0), FLOAT(-1.2909998893737793), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-0.48500001430511475), FLOAT(-0.0), FLOAT(-1.5679998397827148), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(11), FLOAT(1.2379999160766602), FLOAT(0.0), FLOAT(-1.995999813079834), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [LoadVar("VAR_3"), FLOAT(-1.1359996795654297), FLOAT(0.0), FLOAT(-1.9639997482299805), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Ei, você. O que tá fazendo com esse terminal?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvDeskBanEnd'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(40301), INT(0), INT(1)])
    CallFunction("chr_turn_to_chr", [INT(40301), INT(0), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(40301)])
    Command("Cmd_text_06", [INT(40301), '<#E[K]#M_2#B_0>', '<KR>...Quem são vocês?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvKintyoTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(40301), '<#E_K#M_2#B_0>', '<KR>Este é solo sagrado. Estorvos devem desaparecer!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(40301), FLOAT(0.06999999284744263), FLOAT(0.0), FLOAT(-1.9689998626708984), FLOAT(2.0), INT(3), INT(0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [LoadVar("VAR_3"), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41028), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41107), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.11100000143051147), FLOAT(0.43199992179870605), FLOAT(-5.156999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.932998657226562), FLOAT(-15.444999694824219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6889996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.20399999618530273), FLOAT(0.43199992179870605), FLOAT(-5.129999160766602), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.932998657226562), FLOAT(-15.444999694824219), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6889996528625488), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(50.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.08899998664855957), FLOAT(0.0), FLOAT(-2.802000045776367), FLOAT(180.61395263671875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.3700000047683716), FLOAT(-0.0), FLOAT(-3.344999313354492), FLOAT(203.00299072265625)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(0.015999995172023773), FLOAT(0.0), FLOAT(-5.0970001220703125), FLOAT(317.9119873046875)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvTaore1'])
    Command("Cmd_text_06", [INT(40301), '<#E[9]#M[F]#B_0>', '<KR>Guh...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(11), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<KR>A gente não ia conversar com ele?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11), '<#E[9]#M_2#B_0>', '<K>Isso foi legítima defesa.', INT(10), '...Talvez meu plano original fosse ingênuo demais.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_6#M[2]#B_0>', '<K>(Mas tem algo nisso que é...)'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<KR>Vamos investigar o terminal enquanto temos a', INT(10), 'chance.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_49')

    Label("Loc_48")

    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Vou fazer isso rápido.'])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(-0.23100000619888306), FLOAT(1.3259997367858887), FLOAT(-6.39900016784668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.722000122070312), FLOAT(-171.125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8550000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.375), FLOAT(-0.0), FLOAT(-4.796998977661133), FLOAT(180.0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.375), FLOAT(0.0), FLOAT(-5.836999893188477), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.11100000143051147), FLOAT(0.43199992179870605), FLOAT(-5.156999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.932998657226562), FLOAT(-15.444999694824219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6889996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.20399999618530273), FLOAT(0.43199992179870605), FLOAT(-5.129999160766602), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.932998657226562), FLOAT(-15.444999694824219), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6889996528625488), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.08100000023841858), FLOAT(0.0), FLOAT(-3.4519996643066406), FLOAT(179.906982421875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-1.0989999771118164), FLOAT(-0.0), FLOAT(-2.9369993209838867), FLOAT(179.98199462890625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.6949999332427979), FLOAT(0.0), FLOAT(-2.1110000610351562), FLOAT(181.5169677734375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.12199997901916504), FLOAT(0.0), FLOAT(-1.4379997253417969), FLOAT(179.9859619140625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.48500001430511475), FLOAT(0.0), FLOAT(-1.7149996757507324), FLOAT(179.89996337890625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.0209999084472656), FLOAT(-0.0), FLOAT(-2.9519996643066406), FLOAT(202.8349609375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-1.1359996795654297), FLOAT(0.0), FLOAT(-2.1110000610351562), FLOAT(179.89898681640625)])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(-20.0), FLOAT(-20.0), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-0.02799999713897705), FLOAT(0.0), FLOAT(-5.88599967956543), FLOAT(174.156982421875)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvTaore2'])
    CallFunction("sound_play_se", [INT(41028), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41107), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40301), '<#E[9]#M[F]#B_0>', '<KR>Guh...?'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', '<K>*suspiro* Atirar primeiro e perguntar depois, né?', INT(10), 'Mas talvez a gente não tivesse escolha.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Considerando as circunstâncias, é. Vamos logo e', INT(10), 'dar uma boa olhada neste terminal.'])
    CallFunction("wait_prompt", [])

    Label("Loc_49")

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.6059999465942383), FLOAT(0.34200000762939453), FLOAT(-0.5950000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.660999298095703), FLOAT(-165.968994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0199995040893555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2259998321533203), FLOAT(0.34200000762939453), FLOAT(-0.5230000019073486), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.660999298095703), FLOAT(-165.968994140625), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0199995040893555), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(4), INT(0)])
    CallFunction("chr_look_chr", [LoadVar("VAR_3"), INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(-50.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(40301), '#E[9]#M_2#B_0'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDeskBanLoop'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneLookLoop'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv02005'])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(3.38700008392334), FLOAT(-0.0), FLOAT(1.0199999809265137), FLOAT(271.9329833984375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-0.312999963760376), FLOAT(-0.0), FLOAT(-6.566999435424805), FLOAT(179.99798583984375)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.12699997425079346), FLOAT(0.0), FLOAT(-5.822999954223633), FLOAT(180.61395263671875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.27300000190734863), FLOAT(0.0), FLOAT(-4.864999771118164), FLOAT(179.9969482421875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.8539998531341553), FLOAT(0.0), FLOAT(-4.918998718261719), FLOAT(180.25)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.5), FLOAT(0.0), FLOAT(-5.743000030517578), FLOAT(179.98297119140625)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.21599996089935303), FLOAT(-0.0), FLOAT(-3.0209999084472656), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.744999885559082), FLOAT(0.0), FLOAT(-5.684999465942383), FLOAT(188.865966796875)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-0.9609999656677246), FLOAT(0.0), FLOAT(-5.059999465942383), FLOAT(179.98297119140625)])
    CallFunction("map_obj_set_pos", ['g06isu02', FLOAT(-1.1499996185302734), FLOAT(-0.0), FLOAT(-6.006999969482422)])
    CallFunction("map_obj_set_rot", ['g06isu02', FLOAT(180.0), FLOAT(36.12799072265625), FLOAT(180.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B[3]>', '<K>Tô vendo um histórico de invasão nos monitores da rua', INT(10), 'usando a rede orbal da torre...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<K>Exatamente como pensamos. Parece que estavam usando isso pra', INT(10), 'inserir as imagens subliminares remotamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.10999998450279236), FLOAT(1.114999771118164), FLOAT(-6.218999862670898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.940999984741211), FLOAT(-16.797996520996094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.238999366760254), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.019999995827674866), FLOAT(1.114999771118164), FLOAT(-6.177999496459961), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.940999984741211), FLOAT(-16.797996520996094), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.238999366760254), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.05399999022483826), FLOAT(0.0), FLOAT(-5.822999954223633), FLOAT(180.61395263671875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.4429999589920044), FLOAT(0.0), FLOAT(-4.864999771118164), FLOAT(189.88299560546875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(1.1299996376037598), FLOAT(-0.0), FLOAT(-4.918998718261719), FLOAT(189.38995361328125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.5), FLOAT(-0.0), FLOAT(-5.743000030517578), FLOAT(160.69195556640625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.744999885559082), FLOAT(0.0), FLOAT(-5.684999465942383), FLOAT(195.73797607421875)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-0.6189999580383301), FLOAT(0.0), FLOAT(-4.956998825073242), FLOAT(153.71099853515625)])
    CallFunction("chr_look_chr", [INT(0), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(4), INT(0)])
    CallFunction("chr_look_chr", [LoadVar("VAR_3"), INT(4), INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_0#B_0>', 'Podemos parar isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6), INT(11), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(6), '<#E_8#M_2#B_0>', 'Sobre isso... Parece ter medidas de segurança', INT(10), 'complexas utilizando travas orbais.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(6), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(6), '<#E[9]#M_2#B_0>', 'Pode ser difícil desligar à força. E é possível', INT(10), 'que um movimento errado resulte na perda', INT(10), 'das informações armazenadas...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', 'Então talvez este seja um trabalho para a Mare?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'É, talvez a gente consiga passar com o hacking', INT(10), 'do holo core.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneLookEnd'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDeskBanEnd'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.4779999256134033), FLOAT(0.9010000228881836), FLOAT(-7.231998443603516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.01599884033203), FLOAT(-147.50994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.677999496459961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.05399999022483826), FLOAT(0.0), FLOAT(-5.822999954223633), FLOAT(180.61395263671875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.6029999256134033), FLOAT(0.0), FLOAT(-5.529998779296875), FLOAT(160.69195556640625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(1.1299996376037598), FLOAT(-0.0), FLOAT(-4.918998718261719), FLOAT(211.93695068359375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-0.8309998512268066), FLOAT(0.0), FLOAT(-6.410999298095703), FLOAT(179.99798583984375)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(57.64599609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.05399999022483826), FLOAT(0.0), FLOAT(-6.171998977661133), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneHold'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_0#B_0>', '<KR>É tudo seu, Van!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Certo, então—mãos à obra!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_turn", [INT(4)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xd2e5
    set_current_function("QSV212_04_01_END")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(104), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndMiniGameStart', UNDEF(0x0)],
    )

#Instructions QSV212_04_01_END

    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("QSV212_04_01_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    Command("Cmd_unknown_11_00", [INT(5), INT(104), INT(1), INT(0), INT(1)])
    CallFunctionFromAnotherScript("system", "OnEventEndMiniGameStart", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd408
    set_current_function("QSV212_04_01_SELECT_00")
    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Questioná-lo sobre a situação', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Nocauteá-lo sem fazer perguntas', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['O que devemos fazer?', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(34626), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Questioná-lo sobre a situação', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Nocauteá-lo sem fazer perguntas', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['O que devemos fazer?', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(34626), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions QSV212_04_01_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_50", equal(LoadResult(0), INT(-1)))
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    CallFunction("ui_set_alignment_select_item", [INT(0), 'Questioná-lo sobre a situação'])
    CallFunction("ui_set_alignment_select_item", [INT(1), 'Nocauteá-lo sem fazer perguntas'])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("ui_open_alignment_select", ['O que devemos fazer?', INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("set_flag", [INT(34626)])

    Label("Loc_51")

    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    POP(4)

    Label("Loc_50")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd516
    set_current_function("QSV212_04_02")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(7367), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1589999794960022), UNDEF(0x0), FLOAT(1.2909998893737793), UNDEF(0x0), FLOAT(-6.059000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.45699691772461), UNDEF(0x0), FLOAT(-13.77499771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.803999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0711b', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e47evt10', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.822999954223633), UNDEF(0x0), FLOAT(180.61395263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.864999771118164), UNDEF(0x0), FLOAT(189.88299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-4.918998718261719), UNDEF(0x0), FLOAT(211.93695068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8919999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.660999298095703), UNDEF(0x0), FLOAT(130.698974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.684999465942383), UNDEF(0x0), FLOAT(195.73797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.312999963760376), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-6.566999435424805), UNDEF(0x0), FLOAT(179.99798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6189999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.956998825073242), UNDEF(0x0), FLOAT(153.71099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(3.38700008392334), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.0199999809265137), UNDEF(0x0), FLOAT(271.9329833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = ['g06isu02', UNDEF(0x0), FLOAT(-1.6770000457763672), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.08599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = ['g06isu02', UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(36.12799072265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskBanLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11910), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(4018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'All right, we did it!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Hah. Nice work.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'You go, Van! Nice work.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Heh. Your skills are superb.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "We've succeeded in completely blocking the hacking", UNDEF(0x0), INT(10), UNDEF(0x0), 'to each location!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "I'll secure the stored information!", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41000), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07699999213218689), UNDEF(0x0), FLOAT(2.0920000076293945), UNDEF(0x0), FLOAT(-7.996999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.058998107910156), UNDEF(0x0), FLOAT(-159.92095947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.133999824523926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8619999885559082), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(2.0959997177124023), UNDEF(0x0), FLOAT(-7.99799919128418), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>This is...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'anime', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>...the white image used for subliminal imprinting.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>The picture was mostly obscured by noise before, but', UNDEF(0x0), INT(10), UNDEF(0x0), 'this is the full thing.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<KR>I-It says 'A∵D'... Isn't that like the people Van fought", UNDEF(0x0), INT(10), UNDEF(0x0), 'last night?!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Alter Dawn... That's the name we heard this", UNDEF(0x0), INT(10), UNDEF(0x0), 'morning.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<KR>Who woulda guessed this'd be about the people we're", UNDEF(0x0), INT(10), UNDEF(0x0), 'after?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(-6.073999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.468999862670898), UNDEF(0x0), FLOAT(-54.99800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9429998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06999999284744263), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(-5.940999984741211), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.468999862670898), UNDEF(0x0), FLOAT(-54.99800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9429998397827148), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.25799989700317383), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.151998519897461), UNDEF(0x0), FLOAT(189.88299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'This is only speculation based on what we know...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "But perhaps they're using this footage to lure", UNDEF(0x0), INT(10), UNDEF(0x0), 'particular people to A∵D.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Do you mean that they were gathering people who', UNDEF(0x0), INT(10), UNDEF(0x0), 'met their standards by transmitting this image?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'No freaking way...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Th-That couldn't be...", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '...That seems sensible.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(34535), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.035999998450279236), UNDEF(0x0), FLOAT(1.3919997215270996), UNDEF(0x0), FLOAT(-5.71099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.785999298095703), UNDEF(0x0), FLOAT(-15.747997283935547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5829997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.12699997425079346), UNDEF(0x0), FLOAT(1.3919997215270996), UNDEF(0x0), FLOAT(-5.684999465942383), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.785999298095703), UNDEF(0x0), FLOAT(-15.747997283935547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5829997062683105), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.864999771118164), UNDEF(0x0), FLOAT(189.88299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Remember Ginny's disappearance from the", UNDEF(0x0), INT(10), UNDEF(0x0), 'sharehouse this morning?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'That flash we saw on her computer screen might well', UNDEF(0x0), INT(10), UNDEF(0x0), 'have been this image.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), '...!', UNDEF(0x0), INT(10), UNDEF(0x0), 'N-Now that you mention it...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Then that incident might also be related...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "There's a non-zero chance of that, for sure.", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'I take it this is all you were able to salvage?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04399999976158142), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(-6.43699836730957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.980998992919922), UNDEF(0x0), FLOAT(-11.20199966430664), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5399999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(-6.409999847412109), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.980998992919922), UNDEF(0x0), FLOAT(-11.20199966430664), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5399999618530273), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.864999771118164), UNDEF(0x0), FLOAT(189.88299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Right. There was hardly any important information', UNDEF(0x0), INT(10), UNDEF(0x0), 'left on the terminal.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Or any information at all, really, judging by the data', UNDEF(0x0), INT(10), UNDEF(0x0), 'records.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'The man operating the terminal must have been just', UNDEF(0x0), INT(10), UNDEF(0x0), 'another victim...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "I expect it'll be difficult to trace this any further", UNDEF(0x0), INT(10), UNDEF(0x0), 'from here.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Maybe so... But even just knowin' this is related to", UNDEF(0x0), INT(10), UNDEF(0x0), 'A∵D is a win in my book.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(33.183990478515625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7639999389648438), UNDEF(0x0), FLOAT(0.4299999475479126), UNDEF(0x0), FLOAT(1.1129999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.529998779296875), UNDEF(0x0), FLOAT(158.4429931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7119998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.608999252319336), UNDEF(0x0), FLOAT(0.4299999475479126), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.529998779296875), UNDEF(0x0), FLOAT(158.4429931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7119998931884766), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.9509999752044678), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.250999927520752), UNDEF(0x0), FLOAT(36.38800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.352999687194824), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5159997940063477), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Tower Staff Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Ugh... A...D...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0399999618530273), UNDEF(0x0), FLOAT(0.4299999475479126), UNDEF(0x0), FLOAT(0.9519999027252197), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.800998687744141), UNDEF(0x0), FLOAT(125.01300048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.544999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.2069997787475586), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.9719998836517334), UNDEF(0x0), FLOAT(99.00997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), '<K><S5>Wake up!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Tower Staff Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[E]#M_6#B_0>', UNDEF(0x0), 'Huh...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), '...Wh-What have I been doing...?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[E]#M_0#B_0>', UNDEF(0x0), '<K>Ah!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<K>You revived him with chi, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>Figured it worked on those guys last night, too. Other', UNDEF(0x0), INT(10), UNDEF(0x0), 'than Jeffrey.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Maybe I could use it to restore our client's health, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[E]#M_0#B_0>', UNDEF(0x0), "<K>Yes! Let's get back to her with everything we've", UNDEF(0x0), INT(10), UNDEF(0x0), 'learned!', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After that, the group entrusted the staff member to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the guild and left Trion Tower...', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>They then made their way back to the client.', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV212_04_02

    CallFunction("EVENT_BEGIN", [INT(7367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1589999794960022), FLOAT(1.2909998893737793), FLOAT(-6.059000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.45699691772461), FLOAT(-13.77499771118164), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.803999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_52", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")

    Label("Loc_52")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_53", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(5))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")

    Label("Loc_53")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_54", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(10))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_54")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0711b', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e47evt10', '', INT(0)])
    JumpWhenFalse("Loc_55", LoadVar("VAR_0"))
    CallFunction("chr_create", [INT(3), '', '', INT(0)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", LoadVar("VAR_1"))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", LoadVar("VAR_2"))
    CallFunction("chr_create", [INT(10), '', '', INT(0)])

    Label("Loc_57")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40802)])
    JumpWhenFalse("Loc_58", LoadVar("VAR_0"))
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])

    Label("Loc_58")

    JumpWhenFalse("Loc_59", LoadVar("VAR_1"))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_59")

    JumpWhenFalse("Loc_60", LoadVar("VAR_2"))
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])

    Label("Loc_60")

    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.05399999022483826), FLOAT(0.0), FLOAT(-5.822999954223633), FLOAT(180.61395263671875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.4429999589920044), FLOAT(0.0), FLOAT(-4.864999771118164), FLOAT(189.88299560546875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(1.1299996376037598), FLOAT(-0.0), FLOAT(-4.918998718261719), FLOAT(211.93695068359375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.8919999599456787), FLOAT(0.0), FLOAT(-5.660999298095703), FLOAT(130.698974609375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(0.744999885559082), FLOAT(0.0), FLOAT(-5.684999465942383), FLOAT(195.73797607421875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-0.312999963760376), FLOAT(-0.0), FLOAT(-6.566999435424805), FLOAT(179.99798583984375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-0.6189999580383301), FLOAT(0.0), FLOAT(-4.956998825073242), FLOAT(153.71099853515625)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(3.38700008392334), FLOAT(-0.0), FLOAT(1.0199999809265137), FLOAT(271.9329833984375)])
    CallFunction("map_obj_set_pos", ['g06isu02', FLOAT(-1.6770000457763672), FLOAT(0.0), FLOAT(-6.08599853515625)])
    CallFunction("map_obj_set_rot", ['g06isu02', FLOAT(180.0), FLOAT(36.12799072265625), FLOAT(180.0)])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(-50.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(40301), '#E[9]#M_2#B_0'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneLookLoop'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDeskBanLoop'])
    CallFunction("chr_look_chr", [INT(1), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(0), INT(0)])
    CallFunction("chr_look_chr", [LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("global_work", [INT(197)])
    JumpWhenFalse("Loc_61", equal(LoadResult(0), INT(1)))
    CallFunction("QuestAddSP", [INT(20), INT(2)])

    Label("Loc_61")

    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11910)])
    CallFunction("SOUND_PLAY_BGM", [INT(4018), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Beleza, conseguimos!'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_62", LoadVar("VAR_0"))
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', 'Hah. Bom trabalho.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_63')

    Label("Loc_62")

    JumpWhenFalse("Loc_64", LoadVar("VAR_2"))
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(10), '<#E_0#M_0#B_0>', 'Mandou bem, Van! Bom trabalho.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_63')

    Label("Loc_64")

    JumpWhenFalse("Loc_63", LoadVar("VAR_1"))
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Heh. Suas habilidades são soberbas.'])
    CallFunction("wait_prompt", [])

    Label("Loc_63")

    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E_0#M_A#B_0>', 'Conseguimos bloquear completamente o hacking', INT(10), 'para cada local!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneLook'])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_0#B_0>', 'Vou garantir as informações armazenadas!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("sound_play_se", [INT(42000), FLOAT(1.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("sound_stop_se", [INT(42000), FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41000), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.07699999213218689), FLOAT(2.0920000076293945), FLOAT(-7.996999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.058998107910156), FLOAT(-159.92095947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.133999824523926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8619999885559082), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(3), 'AniDetachPhone', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniDetachPhone', INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvWait'])
    CallFunction("chr_look_chr", [INT(0), INT(40802), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(40802), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(40802), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(40802), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(40802), INT(0)])
    CallFunction("chr_look_chr", [LoadVar("VAR_3"), INT(40802), INT(0)])
    CallFunction("CHR_SHOW", [INT(40802)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(0.0029999995604157448), FLOAT(2.0959997177124023), FLOAT(-7.99799919128418), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(40802), or1(INT(4), INT(8))])
    CallFunction("chr_create_joint_controller", [INT(40802), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40802), 'world', FLOAT(0.44999992847442627), FLOAT(0.44999992847442627), FLOAT(0.44999992847442627), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Isso é...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_play_animeclip", [INT(40802), 'anime', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<KR>...a imagem branca usada para a impressão subliminar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', '<K>A imagem estava quase toda obscurecida por ruído antes, mas', INT(10), 'esta é a versão completa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_E#M_2#B_0>', "<KR>D-Diz 'A∵D'... Não é tipo o pessoal que o Van lutou", INT(10), 'ontem à noite?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<K>Alter Dawn... Esse é o nome que ouvimos hoje', INT(10), 'de manhã.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<KR>Quem diria que isso seria sobre as pessoas que estamos', INT(10), 'procurando?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(1.2649998664855957), FLOAT(-6.073999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.468999862670898), FLOAT(-54.99800109863281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9429998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.06999999284744263), FLOAT(1.2649998664855957), FLOAT(-5.940999984741211), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.468999862670898), FLOAT(-54.99800109863281), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9429998397827148), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.25799989700317383), FLOAT(0.0), FLOAT(-5.151998519897461), FLOAT(189.88299560546875)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(6), '<#E[1]#M_2#B_0>', 'Isso é apenas especulação com base no que sabemos...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Mas talvez eles estejam usando essa filmagem para atrair', INT(10), 'pessoas específicas para a A∵D.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Quer dizer que eles estavam reunindo pessoas que', INT(10), 'atendiam aos padrões deles transmitindo essa imagem?'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_65", LoadVar("VAR_0"))
    CallFunction("CHR_HEAD_NO", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'Nem ferrando...'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_65")

    JumpWhenFalse("Loc_67", LoadVar("VAR_2"))
    Command("SetAnimation", [INT(10), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'I-Isso não pode ser...'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_67")

    JumpWhenFalse("Loc_66", LoadVar("VAR_1"))
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '...Isso parece sensato.'])
    CallFunction("wait_prompt", [])

    Label("Loc_66")

    CallFunction("flag", [INT(34535)])
    JumpWhenFalse("Loc_68", LoadResult(0))
    CallFunction("camera_lookat", [FLOAT(0.035999998450279236), FLOAT(1.3919997215270996), FLOAT(-5.71099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.785999298095703), FLOAT(-15.747997283935547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5829997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.12699997425079346), FLOAT(1.3919997215270996), FLOAT(-5.684999465942383), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.785999298095703), FLOAT(-15.747997283935547), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5829997062683105), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.4429999589920044), FLOAT(0.0), FLOAT(-4.864999771118164), FLOAT(189.88299560546875)])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Lembram do desaparecimento da Ginny da', INT(10), 'sharehouse hoje de manhã?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Aquele flash que vimos na tela do computador dela bem que', INT(10), 'poderia ter sido essa imagem.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(1), '<#E[E]#M_2#B_0>', '...!', INT(10), 'A-Agora que você falou...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Então aquele incidente também pode estar relacionado...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Tem uma chance não nula disso, com certeza.'])
    CallFunction("wait_prompt", [])

    Label("Loc_68")

    CallFunction("chr_look_chr", [INT(0), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Imagino que isso seja tudo que você conseguiu salvar?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.04399999976158142), FLOAT(1.2649998664855957), FLOAT(-6.43699836730957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.980998992919922), FLOAT(-11.20199966430664), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5399999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.07999998331069946), FLOAT(1.2649998664855957), FLOAT(-6.409999847412109), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.980998992919922), FLOAT(-11.20199966430664), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5399999618530273), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40802)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.4429999589920044), FLOAT(0.0), FLOAT(-4.864999771118164), FLOAT(189.88299560546875)])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E[1]#M_0#B_0>', 'Certo. Quase não tinha informação importante', INT(10), 'sobrando no terminal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_0#B_0>', 'Ou qualquer informação, na verdade, a julgar pelos registros', INT(10), 'de dados.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'O homem operando o terminal deve ter sido apenas', INT(10), 'mais uma vítima...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[9]#M_2#B_0>', 'Imagino que será difícil rastrear isso além', INT(10), 'daqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Pode ser... Mas só de saber que isso tá ligado à', INT(10), 'A∵D já é uma vitória no meu livro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(40301), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(33.183990478515625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.7639999389648438), FLOAT(0.4299999475479126), FLOAT(1.1129999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.529998779296875), FLOAT(158.4429931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7119998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.608999252319336), FLOAT(0.4299999475479126), FLOAT(1.049999713897705), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.529998779296875), FLOAT(158.4429931640625), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7119998931884766), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    CallFunction("chr_stop_turn", [INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.9509999752044678), FLOAT(-0.0), FLOAT(-1.250999927520752), FLOAT(36.38800048828125)])
    CallFunction("chr_look_chr", [INT(0), INT(40301), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(2.352999687194824), FLOAT(0.0), FLOAT(0.5159997940063477), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Funcionário da Torre'])
    Command("Cmd_text_06", [INT(40301), '<#E[9]#M_2#B_0>', 'Ugh... A...D...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0399999618530273), FLOAT(0.4299999475479126), FLOAT(0.9519999027252197), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.800998687744141), FLOAT(125.01300048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.544999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(2.2069997787475586), FLOAT(-0.0), FLOAT(0.9719998836517334), FLOAT(99.00997924804688)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvSquatLoop'])
    CallFunction("camera_vibrate", [FLOAT(0.0299999937415123), FLOAT(0.0299999937415123), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.04999999701976776), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_6#B_0>', '<K><S5>Acorde!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40301), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Funcionário da Torre'])
    Command("Cmd_text_06", [INT(40301), '<#E[E]#M_6#B_0>', 'Hã...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40301), '<#E_8#M_2#B[3]>', '...O-O que eu estive fazendo...?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    Command("Cmd_text_06", [INT(2), '<#E[E]#M_0#B_0>', '<K>Ah!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_A#B_0>', '<K>Você reanimou ele com chi, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(11), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<K>Imaginei que funcionaria naqueles caras ontem à noite também. Tirando', INT(10), 'o Jeffrey.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Talvez eu pudesse usar isso pra restaurar a saúde da nossa cliente também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(1), '<#E[E]#M_0#B_0>', '<K>Sim! Vamos voltar para ela com tudo o que', INT(10), 'aprendemos!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Depois disso, o grupo confiou o funcionário à', INT(10), 'guilda e deixou a Torre Trion...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Eles então fizeram o caminho de volta para a cliente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xf8bd
    set_current_function("QSV212_04_02_END")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV212_04_02_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()