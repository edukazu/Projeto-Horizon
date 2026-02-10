from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1021",
	varin= [['chrNum', UNDEF(0x0)],['chrX', UNDEF(0x0)],['chrZ', UNDEF(0x0)],['standardX', UNDEF(0x0)],['standardZ', UNDEF(0x0)],['lastMenuSel', UNDEF(0x0)],['lastMotSel', UNDEF(0x0)],['lastBtlMotSel', UNDEF(0x0)],['moveOnFlag', UNDEF(0x0)],['lastDadaChr', UNDEF(0x1)]],
	varout= [],
    )
    add_function(
	name= "DadaPlay0422",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0518",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0520",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0520_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0525",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0530",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0603",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0615",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0621",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0627",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0627_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0627_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0702",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0728",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlayMotion",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa)],
	output_args = [INT(0), INT(0), '', '', '', '', '', '', '', ''],
	b0= 0x0,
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
	name= "MO_Front",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestBattleMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveLoop",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(1.299999713897705)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv42625",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv50095",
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
	name= "SkinCheckMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SpeechMouthTestMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TK_Front",
	input_args  = [],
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
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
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
	name= "chr_attach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_release_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_detach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_dynamic_bone",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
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
	name= "chr_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_dynamic_bone_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(0)],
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
	name= "chr_set_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_full_craft",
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
	name= "chr_update",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_wait",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_detach_camera",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_load_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_release",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_origin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "knockDownEndWait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "landWait",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "map_load_mons_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_additem",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_close",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_create",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(32)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_get_cursor_pos",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_is_canceled",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_open",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(1), ''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_set_cursor_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "poseTest",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(1), INT(-1), INT(0), '', INT(2)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "rand",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "wait_f",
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

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xfdcc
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
#original file addr: 0xfde2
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
#original file addr: 0xfdf8
    set_current_function("terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions terminate

    Command("Cmd_system_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe13
    set_current_function("wait_terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_terminate

    Command("Cmd_system_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe2e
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
#original file addr: 0xfe44
    set_current_function("wait_f")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_f

    Command("Cmd_system_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe5a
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
#original file addr: 0xfe84
    set_current_function("chr_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rot

    Command("Cmd_characters_01", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfea9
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
#original file addr: 0xfec4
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
#original file addr: 0xfedf
    set_current_function("chr_move_forward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_forward

    Command("Cmd_characters_0A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xff09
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
#original file addr: 0xff33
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
#original file addr: 0xff5d
    set_current_function("chr_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip

    Command("Cmd_characters_19", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xff78
    set_current_function("chr_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame

    Command("Cmd_characters_1A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xff98
    set_current_function("chr_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_speed

    Command("Cmd_characters_1B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xffb8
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
#original file addr: 0xffe7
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
#original file addr: 0x10016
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
#original file addr: 0x1003b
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
#original file addr: 0x10060
    set_current_function("event_maya_scene_load_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_load_animeclip

    Command("Cmd_event_02", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10080
    set_current_function("event_maya_scene_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_release

    Command("Cmd_event_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10096
    set_current_function("event_maya_scene_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_play_animeclip

    Command("Cmd_event_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x100b1
    set_current_function("event_maya_scene_set_origin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_origin

    Command("Cmd_event_06", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x100e0
    set_current_function("event_maya_scene_detach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_camera

    Command("Cmd_event_0A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x100fb
    set_current_function("event_maya_scene_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_chr

    Command("Cmd_event_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1011b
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
#original file addr: 0x10128
    set_current_function("rand")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions rand

    Command("Cmd_system_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1013f
    set_current_function("debug_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

#Instructions debug_wait

    Command("Cmd_unknown_4_06", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1014c
    set_current_function("map_load_mons_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_mons_table

    Command("Cmd_map_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10162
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
#original file addr: 0x10187
    set_current_function("chr_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_release

    Command("Cmd_characters_1D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1019d
    set_current_function("chr_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_info

    Command("Cmd_characters_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101b4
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
#original file addr: 0x101d5
    set_current_function("chr_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame

    Command("Cmd_characters_27", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101f5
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
#original file addr: 0x1021a
    set_current_function("chr_attach_release_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(73), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_release_obj

    Command("Cmd_characters_49", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10235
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
#original file addr: 0x1025a
    set_current_function("chr_detach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(75), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_detach_obj

    Command("Cmd_characters_4B", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10275
    set_current_function("chr_attach_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(77), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_play_animeclip

    Command("Cmd_characters_4D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102a4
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
#original file addr: 0x102bf
    set_current_function("chr_set_dynamic_bone_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_influence

    Command("Cmd_characters_5F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102e9
    set_current_function("chr_reset_dynamic_bone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(97), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_dynamic_bone

    Command("Cmd_characters_61", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10309
    set_current_function("chr_set_talk_event")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_talk_event

    Command("Cmd_characters_6C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10324
    set_current_function("chr_update")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_update

    Command("Cmd_characters_80", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1033a
    set_current_function("chr_status_full_craft")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_full_craft

    Command("Cmd_battlestatus_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10350
    set_current_function("camera_lookat_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr

    Command("Cmd_camera_0F", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10389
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
#original file addr: 0x103c2
    set_current_function("TALK_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN

    CallFunctionFromAnotherScript("system", "OnTalkBegin", [LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x103ec
    set_current_function("TALK_END")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEndCam', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEnd', UNDEF(0x0)],
    )

#Instructions TALK_END

    CallFunction("event_get_mode", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(3)))
    CallFunctionFromAnotherScript("system", "OnTalkEndCam", [])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunctionFromAnotherScript("system", "OnTalkEnd", [])

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10435
    set_current_function("event_get_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

#Instructions event_get_mode

    Command("Cmd_event_19", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1043e
    set_current_function("menu_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_create

    Command("Cmd_menu_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10463
    set_current_function("menu_additem")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_additem

    Command("AddItemToMenu", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10483
    set_current_function("menu_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_open

    Command("OpenMenu", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x104ad
    set_current_function("menu_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_close

    Command("CloseMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x104c3
    set_current_function("menu_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_wait

    Command("Cmd_menu_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x104d5
    set_current_function("menu_is_canceled")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_is_canceled

    Command("Cmd_menu_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x104e7
    set_current_function("menu_set_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_set_cursor_pos

    Command("Cmd_menu_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10502
    set_current_function("menu_get_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_get_cursor_pos

    Command("Cmd_menu_08", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10514
    set_current_function("effect_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_load

    Command("Cmd_unknown_5_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10539
    set_current_function("effect_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_play

    Command("Cmd_unknown_5_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10568
    set_current_function("effect_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_chr

    Command("Cmd_unknown_5_07", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x105bf
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x105c8
    set_current_function("Reinit")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-11.036998748779297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.9549999237060547), UNDEF(0x0), FLOAT(180.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(180.614990234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.359996795654297), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(-0.9549999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.145999908447266), UNDEF(0x0), FLOAT(178.25396728515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1021', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1021.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr0125', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'a1021.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr0127', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'a1021.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr5121_c70', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr5121', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0000_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0002_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0004_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0006_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0123_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0124_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0125_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0126_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0120_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '宮西部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-11.036998748779297), FLOAT(-0.0), FLOAT(-0.9549999237060547), FLOAT(180.614990234375)])
    CallFunction("chr_turn_to", [INT(65533), FLOAT(180.614990234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_lookat", [FLOAT(-11.359996795654297), FLOAT(1.5999999046325684), FLOAT(-0.9549999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.145999908447266), FLOAT(178.25396728515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_status_full_craft", [INT(24)])
    CallFunction("map_load_mons_table", ['t_mon_a1021'])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(4), INT(0)])
    CallFunction("chr_set_rot", [INT(40000), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1021.TK_Front'])
    CallFunction("chr_create", [INT(40005), 'chr0125', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40005), INT(-2), INT(0), INT(4), INT(0)])
    CallFunction("chr_set_rot", [INT(40005), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [INT(40005), 'a1021.MO_Front'])
    Command("SetAnimation", [INT(40005), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40007), 'chr0127', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40007), INT(-4), INT(0), INT(4), INT(0)])
    CallFunction("chr_set_rot", [INT(40007), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [INT(40007), 'a1021.MO_Front'])
    Command("SetAnimation", [INT(40007), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    CallFunction("chr_create", [add(INT(40002), INT(2)), 'chr5121_c70', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(2)), INT(-12), INT(0), INT(-5), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(6)), 'chr5121', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(6)), INT(-11), INT(0), INT(-5), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(100)), 'chr0000_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(100)), INT(-12), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(102)), 'chr0002_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(102)), INT(-11), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(104)), 'chr0004_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(104)), INT(-10), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(106)), 'chr0006_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(106)), INT(-9), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(110)), 'chr0123_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(110)), INT(-8), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(112)), 'chr0124_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(112)), INT(-7), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(114)), 'chr0125_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(114)), INT(-6), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(116)), 'chr0126_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(116)), INT(-5), INT(0), INT(-10), INT(0)])
    CallFunction("chr_create", [add(INT(40002), INT(108)), 'chr0120_c71', '', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40002), INT(108)), INT(-4), INT(0), INT(-10), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10d06
    set_current_function("poseTest")
    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number01', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number02', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number03', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number04', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number05', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number06', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number07', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number08', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number09', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number10', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number11', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number12', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number13', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number14', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number15', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number16', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions poseTest

    AssignVar("VAR_11", UNDEF(0x0))
    AssignVar("VAR_12", INT(0))
    SetVarToAnotherVarValue("VAR_11", input="VAR_12")

    Label("Loc_25")

    JumpWhenFalse("Loc_2", lowerthan(LoadVar("VAR_11"), LoadVar("PARAM_7")))
    AssignVar("VAR_12", UNDEF(0x0))
    AssignVar("VAR_13", add(LoadVar("PARAM_10"), LoadVar("VAR_11")))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    JumpWhenFalse("Loc_3", equal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [LoadVar("VAR_12"), LoadVar("PARAM_9"), '', INT(0)])
    JUMP('Loc_4')

    Label("Loc_3")

    CallFunction("chr_create", [LoadVar("VAR_12"), '', LoadVar("PARAM_1"), INT(0)])

    Label("Loc_4")

    CallFunction("chr_reset_flag", [LoadVar("VAR_12"), INT(256)])
    AssignVar("VAR_13", UNDEF(0x0))
    AssignVar("VAR_14", INT(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_11"), subtract(LoadVar("PARAM_3"), INT(1))))
    AssignVar("VAR_14", INT(1))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")

    Label("Loc_5")

    CallFunction("chr_set_pos", [LoadVar("VAR_12"), add(add(INT(-10), multiply(LoadVar("VAR_11"), LoadVar("PARAM_0"))), LoadVar("PARAM_6")), INT(0), add(add(INT(-4), LoadVar("VAR_13")), LoadVar("PARAM_5")), INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_12"), LoadVar("PARAM_8"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("VAR_12"), add(LoadVar("VAR_11"), LoadVar("PARAM_2")), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_12"), INT(0), INT(0)])
    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_11"), INT(0)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number01', INT(0)])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_11"), INT(1)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number02', INT(0)])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_11"), INT(2)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number03', INT(0)])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_11"), INT(3)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number04', INT(0)])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_11"), INT(4)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number05', INT(0)])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_11"), INT(5)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number06', INT(0)])

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("VAR_11"), INT(6)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number07', INT(0)])

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_11"), INT(7)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number08', INT(0)])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_11"), INT(8)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number09', INT(0)])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_11"), INT(9)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number10', INT(0)])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_11"), INT(10)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number11', INT(0)])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_11"), INT(11)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number12', INT(0)])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_11"), INT(12)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number13', INT(0)])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_11"), INT(13)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number14', INT(0)])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_11"), INT(14)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number15', INT(0)])

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("VAR_11"), INT(15)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number16', INT(0)])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", lowerthan(LoadVar("VAR_11"), INT(16)))
    CallFunction("effect_play", [LoadVar("VAR_12"), INT(5030), INT(16), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("VAR_12"), INT(16), LoadVar("VAR_12"), INT(0), FLOAT(2.299999237060547), INT(0), INT(0), INT(0), INT(0), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), '', INT(3)])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("PARAM_4"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_12"), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    JUMP('Loc_24')

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("PARAM_4"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_12"), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_24")

    AssignVar("VAR_14", add(LoadVar("VAR_11"), INT(1)))
    SetVarToAnotherVarValue("VAR_11", input="VAR_14")
    POP(8)
    JUMP('Loc_25')

    Label("Loc_2")

    AssignVar("VAR_12", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1133c
    set_current_function("MO_Front")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Lip Synchronization Test', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (no weapon)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (with weapon)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attach local axis for testing', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Skin Check Motion', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Movement OFF in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Move ON in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachAxis', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions MO_Front

    CallFunction("TALK_BEGIN", [or1(INT(512), INT(1024)), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_40")

    JumpWhenFalse("Loc_26", INT(1))
    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste de Sincronia Labial', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (sem arma)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (com arma)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Anexar eixo local para teste', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Movimento de Checagem de Pele', INT(4)])
    JumpWhenFalse("Loc_28", Load32(8))
    CallFunction("menu_additem", [INT(0), 'Movimento DESLIGADO no teste de movimento', INT(5)])
    JUMP('Loc_29')

    Label("Loc_28")

    CallFunction("menu_additem", [INT(0), 'Movimento LIGADO no teste de movimento', INT(5)])

    Label("Loc_29")

    CallFunction("menu_set_cursor_pos", [INT(0), Load32(5)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_30", LoadResult(0))
    JUMP('Loc_26')

    Label("Loc_30")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_2"))
    STORE32(5)

    Label("Loc_27")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("MotionTestMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("MotionTestBattleMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_35")

    JumpWhenFalse("Loc_34", lowerthan(LoadVar("VAR_3"), Load32(0)))
    Command("SetAnimation", [add(INT(40001), LoadVar("VAR_3")), INT(2), 'AniAttachAxis', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_35')

    Label("Loc_34")

    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    POP(4)

    Label("Loc_33")

    JumpWhenFalse("Loc_36", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("SkinCheckMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("VAR_0"), INT(5)))
    AssignVar("VAR_3", subtract(INT(1), Load32(8)))
    STORE32(8)
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("SpeechMouthTestMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("VAR_1"), INT(1)))
    JUMP('Loc_26')

    Label("Loc_39")

    JUMP('Loc_40')

    Label("Loc_26")

    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("terminate", [INT(65534), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x11763
    set_current_function("MotionTestMenu")
    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

#Instructions MotionTestMenu

    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Standby 1', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Standby 2', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Andar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Rodar', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Disparar', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Parar', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Dano (desarmado)', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Sentando numa cadeira', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Queda', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 35 graus', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 35 graus', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 140 graus', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 140 graus', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(6)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_close", [INT(0)])
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_41", or2(or2(or2(nonequal(LoadVar("VAR_3"), INT(5)), nonequal(LoadVar("VAR_3"), INT(6))), nonequal(LoadVar("VAR_3"), INT(7))), or3(or3(equal(Load32(6), INT(2)), equal(Load32(6), INT(3))), equal(Load32(6), INT(4)))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0)])
    CallFunction("chr_update", [INT(65534)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_41")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(6)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_42", or3(LoadResult(0), equal(LoadVar("VAR_3"), INT(100))))
    AssignVar("VAR_6", INT(0))
    STORE32(5)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    POP(24)
    Return()

    Label("Loc_42")

    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_43", equal(LoadVar("VAR_3"), INT(0)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2End', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("VAR_3"), INT(1)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("VAR_3"), INT(2)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWalk', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("VAR_3"), INT(3)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvRun', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_3"), INT(4)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvDash', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', INT(12)])

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_3"), INT(5)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_3"), INT(6)))
    CallFunction("chr_turn_to", [INT(65534), INT(-90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_3"), INT(7)))
    CallFunction("chr_turn_to", [INT(65534), INT(90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_3"), INT(8)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_3"), INT(9)))
    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_261"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_261")

    Command("SetAnimation", [INT(65534), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    JUMP('Loc_53')

    Label("Loc_52")

    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_53"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_3"), INT(10)))
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(5))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_6"), LoadVar("VAR_8"), LoadVar("VAR_7"), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniFall', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(2), 'landWait', INT(65534), LoadVar("VAR_8")])
    CallFunction("wait_terminate", [INT(65534), INT(2)])
    POP(12)

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_3"), INT(11)))
    CallFunction("chr_turn_to", [INT(65534), INT(-35), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_3"), INT(12)))
    CallFunction("chr_turn_to", [INT(65534), INT(35), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_3"), INT(13)))
    CallFunction("chr_turn_to", [INT(65534), INT(-140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_3"), INT(14)))
    CallFunction("chr_turn_to", [INT(65534), INT(140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_58")

    AssignVar("VAR_6", INT(0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x12207
    set_current_function("MoveLoop")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions MoveLoop

    JumpWhenFalse("Loc_59", equal(Load32(8), INT(0)))
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_59")

    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_flag", [INT(65534), INT(4)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", multiply(LoadVar("PARAM_0"), FLOAT(7.5)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_61")

    JumpWhenFalse("Loc_60", INT(1))
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), INT(0), INT(0), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(65534), LoadVar("VAR_1"), LoadVar("PARAM_0"), INT(0), INT(128)])
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), LoadVar("VAR_1"), divide(LoadVar("VAR_1"), LoadVar("PARAM_0")), INT(0), INT(-1)])
    CallFunction("wait", [divide(LoadVar("VAR_1"), LoadVar("PARAM_0"))])
    CallFunction("chr_move_forward", [INT(65534), negative(LoadVar("VAR_1")), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(1), INT(1)])
    JUMP('Loc_61')

    Label("Loc_60")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1239a
    set_current_function("landWait")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniLand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions landWait


    Label("Loc_63")

    JumpWhenFalse("Loc_62", greaterthan(LoadVar("PARAM_0"), INT(1)))
    CallFunction("chr_info", [LoadVar("PARAM_1"), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("PARAM_0", input="VAR_2")
    CallFunction("wait_f", [INT(1)])
    JUMP('Loc_63')

    Label("Loc_62")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniLand', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1241a
    set_current_function("MotionTestBattleMenu")
    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MotionTestBattleMenu

    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Sacar arma', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Standby de combate', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Guardar arma', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Guardar arma (rápido)', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Ação enquanto espera batalha', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Carregando arma', INT(17)])
    CallFunction("menu_additem", [INT(0), 'Recuar com arma', INT(18)])
    CallFunction("menu_additem", [INT(0), 'Andar pra esquerda com arma', INT(19)])
    CallFunction("menu_additem", [INT(0), 'Andar pra direita com arma', INT(20)])
    CallFunction("menu_additem", [INT(0), 'Correr com arma', INT(41)])
    CallFunction("menu_additem", [INT(0), 'Disparada com arma', INT(42)])
    CallFunction("menu_additem", [INT(0), 'Parar de correr com arma', INT(43)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 1', INT(21)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 2', INT(22)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 3', INT(23)])
    CallFunction("menu_additem", [INT(0), 'Carga de ataque de campo', INT(24)])
    CallFunction("menu_additem", [INT(0), 'Pulo de ataque de campo', INT(25)])
    CallFunction("menu_additem", [INT(0), 'Passo pra trás', INT(26)])
    CallFunction("menu_additem", [INT(0), 'Passo pra frente', INT(27)])
    CallFunction("menu_additem", [INT(0), 'Dano', INT(28)])
    CallFunction("menu_additem", [INT(0), 'Incapacidade de lutar', INT(29)])
    CallFunction("menu_additem", [INT(0), 'Morrendo', INT(30)])
    CallFunction("menu_additem", [INT(0), 'Morrendo dano médio', INT(31)])
    CallFunction("menu_additem", [INT(0), 'Sendo arremessado', INT(32)])
    CallFunction("menu_additem", [INT(0), 'Esquiva com rolamento pra frente', INT(33)])
    CallFunction("menu_additem", [INT(0), 'Esquiva com mortal pra trás', INT(34)])
    CallFunction("menu_additem", [INT(0), 'Conjurando', INT(35)])
    CallFunction("menu_additem", [INT(0), 'Dano durante conjuração', INT(36)])
    CallFunction("menu_additem", [INT(0), 'Ativação de Arts', INT(37)])
    CallFunction("menu_additem", [INT(0), 'Usar item', INT(38)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita com arma', INT(39)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda com arma', INT(40)])
    CallFunction("menu_additem", [INT(0), 'Ataque com arma', INT(44)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(7)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_64", or2(or2(nonequal(LoadVar("VAR_3"), INT(39)), nonequal(LoadVar("VAR_3"), INT(40))), nonequal(LoadVar("VAR_3"), INT(43))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_64")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(7)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_65", or3(LoadResult(0), equal(LoadVar("VAR_3"), INT(100))))
    CallFunction("menu_close", [INT(0)])
    AssignVar("VAR_6", INT(0))
    STORE32(5)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    POP(24)
    Return()

    Label("Loc_65")

    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_66", equal(LoadVar("VAR_3"), INT(12)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_66")

    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_3"), INT(13)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_67")

    JumpWhenFalse("Loc_68", equal(LoadVar("VAR_3"), INT(14)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_3"), INT(15)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDisarmShort', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_69")

    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_3"), INT(16)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWaitAction', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_3"), INT(17)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalk', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_3"), INT(18)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkBack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("VAR_3"), INT(19)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkLeft', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("VAR_3"), INT(20)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkRight', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_74")

    JumpWhenFalse("Loc_75", equal(LoadVar("VAR_3"), INT(21)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack1', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_75")

    JumpWhenFalse("Loc_76", equal(LoadVar("VAR_3"), INT(22)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_76")

    JumpWhenFalse("Loc_77", equal(LoadVar("VAR_3"), INT(23)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_3"), INT(24)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattackCharge', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("VAR_3"), INT(25)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvJumpAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("VAR_3"), INT(26)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlBackStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_80")

    JumpWhenFalse("Loc_81", equal(LoadVar("VAR_3"), INT(27)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlFrontStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_81")

    JumpWhenFalse("Loc_82", equal(LoadVar("VAR_3"), INT(28)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_82")

    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_3"), INT(29)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDead', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_83")

    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_3"), INT(30)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_84")

    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_3"), INT(31)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDamageWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_85")

    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_3"), INT(32)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlKnockDown', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(2), 'knockDownEndWait', INT(65534)])

    Label("Loc_86")

    JumpWhenFalse("Loc_87", equal(LoadVar("VAR_3"), INT(33)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_87")

    JumpWhenFalse("Loc_88", equal(LoadVar("VAR_3"), INT(34)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlBackRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_88")

    JumpWhenFalse("Loc_89", equal(LoadVar("VAR_3"), INT(35)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_89")

    JumpWhenFalse("Loc_90", equal(LoadVar("VAR_3"), INT(36)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDamageAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_90")

    JumpWhenFalse("Loc_91", equal(LoadVar("VAR_3"), INT(37)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlArts', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_91")

    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_3"), INT(38)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlItem', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_92")

    JumpWhenFalse("Loc_93", equal(LoadVar("VAR_3"), INT(39)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlTurnR', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [INT(65534), INT(-90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_93")

    JumpWhenFalse("Loc_94", equal(LoadVar("VAR_3"), INT(40)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlTurnL', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [INT(65534), INT(90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_94")

    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_3"), INT(41)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlRun', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_95")

    JumpWhenFalse("Loc_96", equal(LoadVar("VAR_3"), INT(42)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlDash', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(12.0)])

    Label("Loc_96")

    JumpWhenFalse("Loc_97", equal(LoadVar("VAR_3"), INT(43)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_97")

    JumpWhenFalse("Loc_98", equal(LoadVar("VAR_3"), INT(44)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_98")

    AssignVar("VAR_6", INT(0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x1342c
    set_current_function("knockDownEndWait")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions knockDownEndWait

    CallFunction("wait_f", [INT(100)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvBtlKnockDownEnd', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13475
    set_current_function("SkinCheckMenu")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions SkinCheckMenu

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Confirmação de Corpo Inteiro', INT(1)])
    CallFunction("menu_additem", [INT(0), 'CW', INT(2)])
    CallFunction("menu_additem", [INT(0), 'rotação do ombro esquerdo', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_99", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(5)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_99")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_100", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck2'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_100")

    JumpWhenFalse("Loc_101", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck3'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_101")

    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck4'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_102")

    AssignVar("VAR_2", INT(0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x13716
    set_current_function("SpeechMouthTestMenu")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions SpeechMouthTestMenu

    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Head_Point', FLOAT(0.0), FLOAT(-0.04999999701976776), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [INT(0), FLOAT(180.0), FLOAT(-0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6710000038146973), FLOAT(0.5), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'expressão padrão', INT(1)])
    CallFunction("menu_additem", [INT(0), 'espada real (oposto de arma de treino sem fio ou de madeira) (prática)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'risada', INT(3)])
    CallFunction("menu_additem", [INT(0), 'grito', INT(4)])
    CallFunction("menu_additem", [INT(0), 'surpresa', INT(5)])
    CallFunction("menu_additem", [INT(0), 'sorriso', INT(6)])
    CallFunction("menu_additem", [INT(0), 'sorriso irônico', INT(7)])
    CallFunction("menu_additem", [INT(0), 'angústia', INT(8)])
    CallFunction("menu_additem", [INT(0), 'suspiro', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(100), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_103", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(5)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_103")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", 'jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", 'where you eat where you sleep where you live bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", "Schuringan's Gourindai, Gourindai's Pompocopy of Gourindai.")
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", "Pompoconer's Chokusuke of Chokusuke Life")
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_104", LoadResult(0))
    AssignVar("VAR_5", 'Ceccheccoli Cecchecorissa Lisa Samangan')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'Sansa manganese Houman chech')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_1"))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_2"))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_104")

    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_105", LoadResult(0))
    AssignVar("VAR_5", 'Patchon Bo Mooi Noi Noi Chakareta Patong Pangkoraketong')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'nora lattu ture ley loton pola pola peton puro lattu tan tan')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'Phap lak Moi Noi Noi Chakareta Patton Pangkoraket Thong')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", 'Auracco porchettino popolattanso.')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_105")

    JumpWhenFalse("Loc_106", equal(LoadVar("VAR_0"), INT(1)))
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_106")

    JumpWhenFalse("Loc_107", equal(LoadVar("VAR_0"), INT(2)))
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_107")

    JumpWhenFalse("Loc_108", equal(LoadVar("VAR_0"), INT(3)))
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_108")

    JumpWhenFalse("Loc_109", equal(LoadVar("VAR_0"), INT(4)))
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_109")

    JumpWhenFalse("Loc_110", equal(LoadVar("VAR_0"), INT(5)))
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_110")

    JumpWhenFalse("Loc_111", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_111")

    JumpWhenFalse("Loc_112", equal(LoadVar("VAR_0"), INT(7)))
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_112")

    JumpWhenFalse("Loc_113", equal(LoadVar("VAR_0"), INT(8)))
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_113")

    JumpWhenFalse("Loc_114", equal(LoadVar("VAR_0"), INT(9)))
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_114")

    CallFunction("reset_flag", [INT(3)])
    AssignVar("VAR_5", INT(0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x14078
    set_current_function("DadaPlayMotion")
    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions DadaPlayMotion

    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), or1(INT(2), INT(4))])
    AssignVar("VAR_12", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_13", LoadResult(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    AssignVar("VAR_13", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_14", LoadResult(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    AssignVar("VAR_14", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_15", LoadResult(0))
    SetVarToAnotherVarValue("VAR_14", input="VAR_15")
    AssignVar("VAR_15", UNDEF(0x0))
    AssignVar("VAR_16", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_15", input="VAR_16")
    JumpWhenFalse("Loc_115", nonequal(Load32(9), LoadVar("PARAM_11")))
    JumpWhenFalse("Loc_116", nonequal(Load32(9), ''))
    CallFunction("chr_release", [LoadVar("VAR_15")])

    Label("Loc_116")

    CallFunction("chr_create", [LoadVar("VAR_15"), LoadVar("PARAM_11"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_15"), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_15"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_15"), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])
    AssignVar("VAR_16", LoadVar("PARAM_11"))
    STORE32(9)

    Label("Loc_115")

    JumpWhenFalse("Loc_117", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(1)), LoadVar("PARAM_2"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(1)), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])

    Label("Loc_117")

    JumpWhenFalse("Loc_118", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(2)), LoadVar("PARAM_1"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(2)), LoadVar("VAR_12"), LoadVar("VAR_13"), subtract(LoadVar("VAR_14"), FLOAT(0.7999999523162842)), INT(0)])

    Label("Loc_118")

    JumpWhenFalse("Loc_119", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(3)), LoadVar("PARAM_0"), '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(3)), LoadVar("VAR_12"), add(LoadVar("VAR_13"), FLOAT(0.7799999713897705)), subtract(LoadVar("VAR_14"), FLOAT(0.44999992847442627)), INT(0)])

    Label("Loc_119")

    AssignVar("VAR_16", LoadVar("PARAM_10"))
    AssignVar("VAR_17", ' ')
    AssignVar("VAR_18", LoadVar("PARAM_8"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_120", nonequal(LoadVar("PARAM_7"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_7")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_7"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_120")

    JumpWhenFalse("Loc_121", nonequal(LoadVar("PARAM_6"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_6")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), INT(1)])

    Label("Loc_121")

    JumpWhenFalse("Loc_122", nonequal(LoadVar("PARAM_4"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_4")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_4"), INT(-1), INT(1), INT(1)])

    Label("Loc_122")

    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_10")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_10"), INT(-1), INT(1), or1(LoadVar("PARAM_9"), INT(1))])
    AssignVar("VAR_16", UNDEF(0x0))
    AssignVar("VAR_17", INT(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Próximo', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Novamente', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Fim', INT(3)])
    CallFunction("menu_open", [INT(0), INT(0), INT(800), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_17", LoadResult(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_123", LoadResult(0))
    AssignVar("VAR_17", INT(3))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")

    Label("Loc_123")

    JumpWhenFalse("Loc_124", nonequal(LoadVar("PARAM_5"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_5")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_5")])

    Label("Loc_124")

    JumpWhenFalse("Loc_125", nonequal(LoadVar("PARAM_3"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_3")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_3")])

    Label("Loc_125")

    CallFunction("chr_reset_flag", [INT(65533), or1(INT(2), INT(4))])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    JumpWhenFalse("Loc_126", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(1))])

    Label("Loc_126")

    JumpWhenFalse("Loc_127", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(2))])

    Label("Loc_127")

    JumpWhenFalse("Loc_128", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(3))])

    Label("Loc_128")

    AssignVar("VAR_17", LoadVar("VAR_16"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1478a
    set_current_function("TK_Front")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for April 22', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for April 28', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 20', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 20', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 25', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 30', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Jumping off the station street connecting bridge', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 15', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 21', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 27', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Nadia running with bread in her mouth', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Ix_Yorda holding up Apeiron', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for July 02', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Bombs are thrown in and rolling', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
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

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Front

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_149")

    JumpWhenFalse("Loc_129", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 22 de Abril', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 28 de Abril', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 20 de Maio', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 20 de Maio', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 25 de Maio', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 30 de Maio', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Pulando da ponte de conexão da rua da estação', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 15 de Junho', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 21 de Junho', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 27 de Junho', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Nadia correndo com pão na boca', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Ix_Yorda holding up Apeiron', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 02 de Julho', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Bombas são jogadas e rolam', INT(16)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(5)])
    CallFunction("menu_open", [INT(0), INT(800), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_130", LoadResult(0))
    JUMP('Loc_129')

    Label("Loc_130")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", LoadVar("VAR_0"))
    STORE32(5)
    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_2", 'test')
    POP2(1)

    Label("Loc_131")

    JumpWhenFalse("Loc_132", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("PlayTestEv42625", [])

    Label("Loc_132")

    JumpWhenFalse("Loc_133", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("DadaPlay0422", [])

    Label("Loc_133")

    JumpWhenFalse("Loc_134", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("PlayTestEv50095", [])

    Label("Loc_134")

    JumpWhenFalse("Loc_135", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("DadaPlay0518", [])

    Label("Loc_135")

    JumpWhenFalse("Loc_136", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("DadaPlay0520", [])

    Label("Loc_136")

    JumpWhenFalse("Loc_137", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("DadaPlay0520_2", [])

    Label("Loc_137")

    JumpWhenFalse("Loc_138", equal(LoadVar("VAR_0"), INT(7)))
    CallFunction("DadaPlay0525", [])

    Label("Loc_138")

    JumpWhenFalse("Loc_139", equal(LoadVar("VAR_0"), INT(8)))
    CallFunction("DadaPlay0530", [])

    Label("Loc_139")

    JumpWhenFalse("Loc_140", equal(LoadVar("VAR_0"), INT(9)))
    CallFunction("DadaPlay0603", [])

    Label("Loc_140")

    JumpWhenFalse("Loc_141", equal(LoadVar("VAR_0"), INT(10)))
    CallFunction("DadaPlay0615", [])

    Label("Loc_141")

    JumpWhenFalse("Loc_142", equal(LoadVar("VAR_0"), INT(11)))
    CallFunction("DadaPlay0621", [])

    Label("Loc_142")

    JumpWhenFalse("Loc_143", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("DadaPlay0627", [])

    Label("Loc_143")

    JumpWhenFalse("Loc_144", equal(LoadVar("VAR_0"), INT(13)))
    CallFunction("DadaPlay0627_2", [])

    Label("Loc_144")

    JumpWhenFalse("Loc_145", equal(LoadVar("VAR_0"), INT(14)))
    CallFunction("DadaPlay0627_3", [])

    Label("Loc_145")

    JumpWhenFalse("Loc_146", equal(LoadVar("VAR_0"), INT(15)))
    CallFunction("DadaPlay0702", [])

    Label("Loc_146")

    JumpWhenFalse("Loc_147", equal(LoadVar("VAR_0"), INT(16)))
    CallFunction("DadaPlay0728", [])

    Label("Loc_147")

    JumpWhenFalse("Loc_148", equal(LoadVar("VAR_1"), INT(0)))
    POP(4)
    JUMP('Loc_129')

    Label("Loc_148")

    POP(4)
    JUMP('Loc_149')

    Label("Loc_129")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x14cdd
    set_current_function("PlayTestEv42625")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'c00kag00', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e09eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e09eat00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'g00eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'g00eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'e09eat01', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'g03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.11299997568130493), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5260000228881836), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.1499999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6499998569488525), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6499998569488525), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv42625', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv42630', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv42625', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv42630', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'c00kag00', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e09eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e09eat00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'g00eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'g00eat01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'e09eat01', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'g03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.11299997568130493), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5260000228881836), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.1499999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(-90), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6499998569488525), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.6499998569488525), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv42625', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv42630', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv42625', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv42630', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PlayTestEv42625

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", add(INT(40000), INT(104)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", add(INT(40000), INT(105)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5001_c10', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'c00kag00', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'e09eat01', '', or1(or1(INT(2), INT(4)), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'e09eat00', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'g00eat01', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'g00eat01', '', or1(INT(4), INT(8))])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_0"), INT(0), 'e09eat01', INT(0)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_0"), INT(1), 'g03kag17', INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(-0.3999999761581421), INT(0), FLOAT(1.299999713897705), INT(-90)])
    CallFunction("chr_set_pos", [LoadVar("VAR_2"), FLOAT(-0.11299997568130493), FLOAT(0.5), FLOAT(0.5260000228881836), INT(-90)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-0.1499999761581421), FLOAT(0.5), FLOAT(1.6999998092651367), INT(-90)])
    CallFunction("chr_set_pos", [LoadVar("VAR_4"), FLOAT(-0.6499998569488525), FLOAT(0.5), FLOAT(1.6999998092651367), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_5"), FLOAT(-0.6499998569488525), FLOAT(0.5), FLOAT(0.8999998569488525), INT(180)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_0"), INT(0), 'RightHand_Point', 'hold'])
    CallFunction("chr_attach_obj", [LoadVar("VAR_0"), INT(1), 'LeftHand_Point', 'hold'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv42625'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv42630'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv42625', INT(-1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(36), INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv42630', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [LoadVar("VAR_4")])
    CallFunction("chr_release", [LoadVar("VAR_5")])
    CallFunction("chr_attach_release_obj", [INT(65534), INT(0)])
    CallFunction("chr_attach_release_obj", [INT(65534), INT(1)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x15267
    set_current_function("DadaPlay0422")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： シャードの奔流の中、装甲を纏っていく(chr0333 黒いコートの男)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0333', UNDEF(0x0), 'AniEv40731', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06a', UNDEF(0x0), 'AniDetachEqu0301_c06a', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : メア ： メアが両手を腰に胸を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5008', UNDEF(0x0), 'AniEv00230', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv40720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachE13kmo01', UNDEF(0x0), 'AniDetachE13kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 扉を蹴飛ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv50090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 懐からゲネシスの外殻を取り出す(chr0666 グラスゴー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0666', UNDEF(0x0), 'AniEv40735', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c06d', UNDEF(0x0), 'AniDetachEqu0301_c06d', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 倒れている状態から立ち上がる(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv09055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： シャードの奔流の中、装甲を纏っていく(chr0333 黒いコートの男)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0333', UNDEF(0x0), 'AniEv40731', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06a', UNDEF(0x0), 'AniDetachEqu0301_c06a', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : メア ： メアが両手を腰に胸を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5008', UNDEF(0x0), 'AniEv00230', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv40720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachE13kmo01', UNDEF(0x0), 'AniDetachE13kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 扉を蹴飛ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv50090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 懐からゲネシスの外殻を取り出す(chr0666 グラスゴー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0666', UNDEF(0x0), 'AniEv40735', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c06d', UNDEF(0x0), 'AniDetachEqu0301_c06d', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 倒れている状態から立ち上がる(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv09055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0422

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_161")

    JumpWhenFalse("Loc_150", lowerthan(LoadVar("VAR_0"), INT(7)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_151", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： シャードの奔流の中、装甲を纏っていく(chr0333 黒いコートの男)'])
    CallFunction("DadaPlayMotion", ['chr0333', 'AniEv40731', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c06a', 'AniDetachEqu0301_c06a', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_151")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_152", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : メア ： メアが両手を腰に胸を張る'])
    CallFunction("DadaPlayMotion", ['chr5008', 'AniEv00230', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_152")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_153", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)'])
    CallFunction("DadaPlayMotion", ['chr5323', 'AniEv40720', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachE13kmo01', 'AniDetachE13kmo01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_153")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_154", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： 扉を蹴飛ばす'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv50090', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_154")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_155", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 懐からゲネシスの外殻を取り出す(chr0666 グラスゴー)'])
    CallFunction("DadaPlayMotion", ['chr0666', 'AniEv40735', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachEqu0301_c06d', 'AniDetachEqu0301_c06d', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_155")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_156", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 倒れている状態から立ち上がる(chr0785 半グレ)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv09055', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_156")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_157", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_157")

    JumpWhenFalse("Loc_158", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_159')

    Label("Loc_158")

    JumpWhenFalse("Loc_160", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_161')
    JUMP('Loc_159')

    Label("Loc_160")

    JumpWhenFalse("Loc_162", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_163", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_163")

    JUMP('Loc_159')

    Label("Loc_162")

    JUMP('Loc_150')

    Label("Loc_159")

    JUMP('Loc_161')

    Label("Loc_150")

    JumpWhenFalse("Loc_164", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_164")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x15722
    set_current_function("PlayTestEv50095")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'c00isu03', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.430999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.372999906539917), UNDEF(0x0), FLOAT(-127.56500244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv50095', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv50095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'c00isu03', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.430999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.372999906539917), UNDEF(0x0), FLOAT(-127.56500244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv50095', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv50095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv50095

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5119', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'c00isu03', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-1.430999755859375), INT(0), FLOAT(-0.372999906539917), FLOAT(-127.56500244140625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv50095'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv50095', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x15923
    set_current_function("DadaPlay0518")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.929999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.22999995946884155), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71605', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71605', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71610', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71610', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71605', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71605', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71610', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71610', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.929999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.22999995946884155), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71605', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71605', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71610', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71610', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71605', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71605', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71610', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71610', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions DadaPlay0518

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0004', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5005', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(-0.929999828338623), INT(0), FLOAT(0.22999995946884155), INT(90)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv71605'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv71605'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv71610'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv71610'])
    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("VAR_0"), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv71605', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv71605', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv71610', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv71610', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("VAR_0"), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x15c42
    set_current_function("DadaPlay0520")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 頭を抱えながら前を見据える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00260', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 頭を抱えながら絶叫する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00265', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 焔に軽く手を当てる（カムシンに似た構え）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00270', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 胸に手を当てる（カムシンに似た構え）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00271', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 胸に手を当てて、高々と叫びをあげる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00272', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 頭を抱えてうずくまる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv01515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 頭を抱えてうずくまる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv01515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 愕然と膝から落ち、膝立ちになる（chr0318\u3000マクシム）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv02545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 膝から崩れ、前方向に倒れていく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv33110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 剣をふりかぶった後、中空の一点を貫く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv34535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 頭を抱えながら前を見据える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00260', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 頭を抱えながら絶叫する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00265', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 焔に軽く手を当てる（カムシンに似た構え）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00270', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 胸に手を当てる（カムシンに似た構え）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00271', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 胸に手を当てて、高々と叫びをあげる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00272', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 頭を抱えてうずくまる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv01515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 頭を抱えてうずくまる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv01515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 愕然と膝から落ち、膝立ちになる（chr0318\u3000マクシム）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv02545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 膝から崩れ、前方向に倒れていく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv33110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 剣をふりかぶった後、中空の一点を貫く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv34535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0520

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_180")

    JumpWhenFalse("Loc_165", lowerthan(LoadVar("VAR_0"), INT(11)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_166", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 頭を抱えながら前を見据える'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00260', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_166")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_167", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 頭を抱えながら絶叫する'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00265', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_167")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_168", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 焔に軽く手を当てる（カムシンに似た構え）'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00270', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_168")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_169", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 胸に手を当てる（カムシンに似た構え）'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00271', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_169")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_170", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 胸に手を当てて、高々と叫びをあげる'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00272', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_170")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_171", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 頭を抱えてうずくまる'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv01515', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_171")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_172", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： 頭を抱えてうずくまる'])
    CallFunction("DadaPlayMotion", ['chr5001_c10', 'AniEv01515', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_172")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_173", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 愕然と膝から落ち、膝立ちになる（chr0318\u3000マクシム）'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv02545', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_173")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_174", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 膝から崩れ、前方向に倒れていく'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv33110', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_174")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_175", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： 剣をふりかぶった後、中空の一点を貫く'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv34535', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_175")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_176", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_176")

    JumpWhenFalse("Loc_177", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_178')

    Label("Loc_177")

    JumpWhenFalse("Loc_179", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_180')
    JUMP('Loc_178')

    Label("Loc_179")

    JumpWhenFalse("Loc_181", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_182", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_182")

    JUMP('Loc_178')

    Label("Loc_181")

    JUMP('Loc_165')

    Label("Loc_178")

    JUMP('Loc_180')

    Label("Loc_165")

    JumpWhenFalse("Loc_183", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_183")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x16339
    set_current_function("DadaPlay0520_2")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0303', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0421', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv30140', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv34540', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = ['chr0303_m_ev34540_gs', UNDEF(0x0), 'ev34540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv30140', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv34540', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['ev34540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'equ0421', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv30140', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0303', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0421', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), 'Base', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv30140', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv34540', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = ['chr0303_m_ev34540_gs', UNDEF(0x0), 'ev34540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv30140', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv34540', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['ev34540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'equ0421', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv30140', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0520_2

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0303', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0421', '', or1(or1(INT(4), INT(2)), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(10)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_0"), INT(10), 'RightHand_Point', 'hold'])
    CallFunction("chr_attach_play_animeclip", [LoadVar("VAR_0"), INT(10), 'Base', INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv30140'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv34540'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0303_m_ev34540_gs', 'ev34540_gs', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point2', INT(0)])
    CallFunction("event_maya_scene_set_origin", [LoadVar("VAR_0"), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv30140', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv34540', INT(-1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev34540_gs', INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(18), INT(0)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_0"), INT(3), 'equ0421', INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(35), INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(3)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_wait_animeclip", [LoadVar("VAR_0"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv30140', INT(0), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("event_maya_scene_release", [INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1678f
    set_current_function("DadaPlay0525")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0112_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エレイン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5114_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シズナ ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0112_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エレイン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5114_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シズナ ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0525

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_197")

    JumpWhenFalse("Loc_184", lowerthan(LoadVar("VAR_0"), INT(9)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_185", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0112_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_185")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_186", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0120_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_186")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_187", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リオン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0306_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_187")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_188", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : エレイン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5110_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_188")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_189", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : レン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5114_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_189")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_190", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : シズナ ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5117_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_190")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_191", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5119_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_191")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_192", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5302_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_192")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_193", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_193")

    JumpWhenFalse("Loc_194", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_195')

    Label("Loc_194")

    JumpWhenFalse("Loc_196", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_197')
    JUMP('Loc_195')

    Label("Loc_196")

    JumpWhenFalse("Loc_198", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_199", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_199")

    JUMP('Loc_195')

    Label("Loc_198")

    JUMP('Loc_184')

    Label("Loc_195")

    JUMP('Loc_197')

    Label("Loc_184")

    JumpWhenFalse("Loc_200", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_200")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x16d68
    set_current_function("DadaPlay0530")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009_c00', UNDEF(0x0), 'AniEv01115', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009_c00', UNDEF(0x0), 'AniEv01115', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0530

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_207")

    JumpWhenFalse("Loc_201", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_202", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ'])
    CallFunction("DadaPlayMotion", ['chr5009_c00', 'AniEv01115', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_202")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_203", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_203")

    JumpWhenFalse("Loc_204", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_205')

    Label("Loc_204")

    JumpWhenFalse("Loc_206", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_207')
    JUMP('Loc_205')

    Label("Loc_206")

    JumpWhenFalse("Loc_208", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_209", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_209")

    JUMP('Loc_205')

    Label("Loc_208")

    JUMP('Loc_201')

    Label("Loc_205")

    JUMP('Loc_207')

    Label("Loc_201")

    JumpWhenFalse("Loc_210", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_210")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x16f58
    set_current_function("DadaPlay0603")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-41.256988525390625), UNDEF(0x0), FLOAT(6.079999923706055), UNDEF(0x0), FLOAT(14.018997192382812), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv59000', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-41.29798889160156), UNDEF(0x0), FLOAT(7.168998718261719), UNDEF(0x0), FLOAT(13.903999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.5), UNDEF(0x0), FLOAT(25.39599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv59000', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-41.256988525390625), UNDEF(0x0), FLOAT(6.079999923706055), UNDEF(0x0), FLOAT(14.018997192382812), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv59000', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-41.29798889160156), UNDEF(0x0), FLOAT(7.168998718261719), UNDEF(0x0), FLOAT(13.903999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.5), UNDEF(0x0), FLOAT(25.39599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv59000', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0603

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000', '', or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-41.256988525390625), FLOAT(6.079999923706055), FLOAT(14.018997192382812), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv59000'])
    CallFunction("camera_lookat", [FLOAT(-41.29798889160156), FLOAT(7.168998718261719), FLOAT(13.903999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.5), FLOAT(25.39599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv59000', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("event_maya_scene_release", [INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x171ab
    set_current_function("DadaPlay0615")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： 膝から崩れ、前方向に倒れていくアーロン', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv33110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： 膝から崩れ、前方向に倒れていくアーロン', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv33110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0615

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_217")

    JumpWhenFalse("Loc_211", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_212", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アーロン ： 膝から崩れ、前方向に倒れていくアーロン'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv33110', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_212")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_213", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_213")

    JumpWhenFalse("Loc_214", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_215')

    Label("Loc_214")

    JumpWhenFalse("Loc_216", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_217')
    JUMP('Loc_215')

    Label("Loc_216")

    JumpWhenFalse("Loc_218", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_219", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_219")

    JUMP('Loc_215')

    Label("Loc_218")

    JUMP('Loc_211')

    Label("Loc_215")

    JUMP('Loc_217')

    Label("Loc_211")

    JumpWhenFalse("Loc_220", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_220")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1739b
    set_current_function("DadaPlay0621")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 床に置いたパソコンをエスメレーがキータッチしている（ぺたん座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00275', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo90WorldOffset', UNDEF(0x0), 'AniDetachE09kmo90WorldOffset', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00280', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 床に置いたパソコンをエスメレーがキータッチしている（ぺたん座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00275', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo90WorldOffset', UNDEF(0x0), 'AniDetachE09kmo90WorldOffset', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00280', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0621

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_228")

    JumpWhenFalse("Loc_221", lowerthan(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_222", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 床に置いたパソコンをエスメレーがキータッチしている（ぺたん座り）'])
    CallFunction("DadaPlayMotion", ['chr5319', 'AniEv00275', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09kmo90WorldOffset', 'AniDetachE09kmo90WorldOffset', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_222")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_223", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)'])
    CallFunction("DadaPlayMotion", ['chr5319', 'AniEv00280', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_223")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_224", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_224")

    JumpWhenFalse("Loc_225", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_226')

    Label("Loc_225")

    JumpWhenFalse("Loc_227", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_228')
    JUMP('Loc_226')

    Label("Loc_227")

    JumpWhenFalse("Loc_229", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_230", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_230")

    JUMP('Loc_226')

    Label("Loc_229")

    JUMP('Loc_221')

    Label("Loc_226")

    JUMP('Loc_228')

    Label("Loc_221")

    JumpWhenFalse("Loc_231", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_231")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1761a
    set_current_function("DadaPlay0627")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33090', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33100', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33105', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv01080', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv72550', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv72555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0262Spine2', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33090', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(228.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv01080', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33100', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33105', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(228.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv72550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv72555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33090', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33100', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv33105', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv01080', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv72550', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv72555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0262Spine2', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33090', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(228.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv01080', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33100', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv33105', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(228.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv72550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv72555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions DadaPlay0627

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0120', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5119', '', or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(0.5789999961853027), INT(0), FLOAT(0.4309999942779541), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv33090'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv33095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv33100'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv33105'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv01080'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv72550'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv72555'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachEqu0262Spine2', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv33090', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv33095', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(0.5789999961853027), INT(0), FLOAT(0.4309999942779541), FLOAT(228.84197998046875)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv01080', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv33100', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachEqu0262', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv33105', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(0.5789999961853027), INT(0), FLOAT(0.4309999942779541), FLOAT(228.84197998046875)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv72550', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv72555', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x17a4a
    set_current_function("DadaPlay0627_2")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0333', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e16eat00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#G[0]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41590', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41595', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = ['chr5119_m_ev41595_st_gs', UNDEF(0x0), 'ev41595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0333', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE16eat00Head', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41590', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41595', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['ev41595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0333', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e16eat00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#G[0]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41590', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41595', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = ['chr5119_m_ev41595_st_gs', UNDEF(0x0), 'ev41595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0333', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE16eat00Head', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41590', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41595', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['ev41595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0627_2

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5119', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0333', '', or1(or1(INT(4), INT(2)), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'e16eat00', '', or1(or1(INT(4), INT(2)), INT(8))])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#G[0]#L_0#M[5]#B_0'])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv41590'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv41595'])
    CallFunction("event_maya_scene_load_animeclip", ['chr5119_m_ev41595_st_gs', 'ev41595_gs', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point2', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point3', INT(0)])
    CallFunction("event_maya_scene_set_origin", [LoadVar("VAR_0"), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachEqu0333', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachE16eat00Head', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv41590', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv41595', INT(-1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev41595_gs', INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(23), INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(25), INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(5)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("event_maya_scene_release", [INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x17ec6
    set_current_function("DadaPlay0627_3")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0122', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'etc0300', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5409998893737793), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'equ0090', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'equ0090', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39096', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39096', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39097', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39097', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39098', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39098', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39096', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39096', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39097', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39097', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39098', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39098', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0122', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'etc0300', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5409998893737793), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'equ0090', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'equ0090', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39095', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39096', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39096', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39097', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39097', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39098', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39098', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39095', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39096', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39096', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39097', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39097', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39098', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39098', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0627_3

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0122', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'etc0300', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5120', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), FLOAT(0.5409998893737793), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_0"), INT(2), 'equ0090', INT(0)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_2"), INT(2), 'equ0090', INT(0)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_0"), INT(2)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_0"), INT(2), 'RightHand_Point', 'hold'])
    CallFunction("chr_detach_obj", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv39095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39096'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv39096'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv39097'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv39097'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv39098'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv39098'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39095', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv39095', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39096', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv39096', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_0"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_detach_obj", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_2"), INT(2), 'RightHand_Point', 'hold'])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv39097', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv39097', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv39098', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv39098', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("event_maya_scene_release", [INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x18468
    set_current_function("DadaPlay0702")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 眠るように空中に浮いている状態', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv00300', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： アルテラをそっと地面に横たわらせ、シャード結界を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv02045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： アルテラをそっと地面に横たわらせ、シャード結界を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv02550', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 横たわったアルテラが浮き上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv02555', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 顔半分に手をあてつつ、膝立ち状態から立ち上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv03630', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 顔半分に手をあてた状態から、片手を挙げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv03631', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 空いている手で空中を鷲掴むような動きをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv31125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 大剣を振り下ろそうと、高く掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv31126', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 首を掴まれたように体が浮き上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv32715', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： 武器を持った状態でバク転して水面へ落ちていく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv39100', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 眠るように空中に浮いている状態', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv00300', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： アルテラをそっと地面に横たわらせ、シャード結界を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv02045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： アルテラをそっと地面に横たわらせ、シャード結界を張る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv02550', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 横たわったアルテラが浮き上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv02555', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 顔半分に手をあてつつ、膝立ち状態から立ち上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv03630', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 顔半分に手をあてた状態から、片手を挙げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv03631', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 空いている手で空中を鷲掴むような動きをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv31125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 大剣を振り下ろそうと、高く掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv31126', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 首を掴まれたように体が浮き上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv32715', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： 武器を持った状態でバク転して水面へ落ちていく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv39100', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0702

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_247")

    JumpWhenFalse("Loc_232", lowerthan(LoadVar("VAR_0"), INT(11)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_233", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 緋のアルテラ ： 眠るように空中に浮いている状態'])
    CallFunction("DadaPlayMotion", ['chr5009', 'AniEv00300', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_233")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_234", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： アルテラをそっと地面に横たわらせ、シャード結界を張る'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv02045', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_234")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_235", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 緋のアルテラ ： アルテラをそっと地面に横たわらせ、シャード結界を張る'])
    CallFunction("DadaPlayMotion", ['chr5009', 'AniEv02550', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_235")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_236", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 緋のアルテラ ： 横たわったアルテラが浮き上がる'])
    CallFunction("DadaPlayMotion", ['chr5009', 'AniEv02555', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_236")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_237", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 顔半分に手をあてつつ、膝立ち状態から立ち上がる'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv03630', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_237")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_238", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 顔半分に手をあてた状態から、片手を挙げる'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv03631', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_238")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_239", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 空いている手で空中を鷲掴むような動きをする'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv31125', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_239")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_240", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 大剣を振り下ろそうと、高く掲げる'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv31126', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_240")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_241", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： 首を掴まれたように体が浮き上がる'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv32715', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_241")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_242", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： 武器を持った状態でバク転して水面へ落ちていく'])
    CallFunction("DadaPlayMotion", ['chr0120', 'AniEv39100', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_242")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_243", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_243")

    JumpWhenFalse("Loc_244", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_245')

    Label("Loc_244")

    JumpWhenFalse("Loc_246", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_247')
    JUMP('Loc_245')

    Label("Loc_246")

    JumpWhenFalse("Loc_248", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_249", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_249")

    JUMP('Loc_245')

    Label("Loc_248")

    JUMP('Loc_232')

    Label("Loc_245")

    JUMP('Loc_247')

    Label("Loc_232")

    JumpWhenFalse("Loc_250", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_250")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x18b5f
    set_current_function("DadaPlay0728")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 透明人間 ： 爆弾が投げ入れられ、転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chrx010', UNDEF(0x0), 'AniEv88020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE21obj00Up', UNDEF(0x0), 'AniDetachE21obj00Up', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 透明人間 ： 爆弾が投げ入れられ、転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chrx010', UNDEF(0x0), 'AniEv88020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE21obj00Up', UNDEF(0x0), 'AniDetachE21obj00Up', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0728

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(9)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_257")

    JumpWhenFalse("Loc_251", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_252", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 透明人間 ： 爆弾が投げ入れられ、転がる'])
    CallFunction("DadaPlayMotion", ['chrx010', 'AniEv88020', INT(0), LoadVar("VAR_1"), '', 'AniAttachE21obj00Up', 'AniDetachE21obj00Up', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_252")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_253", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_253")

    JumpWhenFalse("Loc_254", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_255')

    Label("Loc_254")

    JumpWhenFalse("Loc_256", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_257')
    JUMP('Loc_255')

    Label("Loc_256")

    JumpWhenFalse("Loc_258", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_259", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_259")

    JUMP('Loc_255')

    Label("Loc_258")

    JUMP('Loc_251')

    Label("Loc_255")

    JUMP('Loc_257')

    Label("Loc_251")

    JumpWhenFalse("Loc_260", nonequal(Load32(9), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_260")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()

    compile()

script()