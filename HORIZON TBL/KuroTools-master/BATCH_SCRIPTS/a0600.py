from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0600",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CreateChara",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x0,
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
	name= "EVENT_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_MapJump",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_04",
	input_args  = [],
	output_args = [],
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
	name= "NPCNatalia_setting",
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
	name= "SET_TALK_FLAG",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "STOPPER_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "STOPPER_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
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
	name= "TK_Gin",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Harry",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Hawker",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Mark",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Monique",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Natalia",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Sheena",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Visualtest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_18_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_19_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_21_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_22_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_2_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_3_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_Harry_Mark_1st",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_common_Harry_Mark_gf",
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
	name= "btl_monster_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "camera_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)],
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
	name= "chr_move_to_path",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), INT(1), INT(0), FLOAT(3.0), FLOAT(0.0)],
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
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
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
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_load_anime_clip",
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
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_entry_jump",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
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
	name= "map_set_heal_obj",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mapjump_open",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1)],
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
	name= "menu_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "mes_popup_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_popup_reset_pos",
	input_args  = [],
	output_args = [],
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

    add_function(
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se3D",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "talk_entry",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_boss_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_chapter_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_chr_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(300), INT(540), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_map_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(840), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_name_visual_wait",
	input_args  = [UNDEF(0x1)],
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

#-------------------------
#original file addr: 0x7dc4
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
#original file addr: 0x7dd6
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
#original file addr: 0x7dec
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
#original file addr: 0x7e02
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
#original file addr: 0x7e18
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
#original file addr: 0x7e42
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
#original file addr: 0x7e5d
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
#original file addr: 0x7e78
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
#original file addr: 0x7e98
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
#original file addr: 0x7eb3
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
#original file addr: 0x7ee7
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
#original file addr: 0x7efd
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
#original file addr: 0x7f18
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
#original file addr: 0x7f42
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
#original file addr: 0x7f58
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
#original file addr: 0x7f87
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
#original file addr: 0x7fb6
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
#original file addr: 0x7fdb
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
#original file addr: 0x8000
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
#original file addr: 0x8025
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
#original file addr: 0x804a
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
#original file addr: 0x8060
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
#original file addr: 0x807b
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
#original file addr: 0x8088
    set_current_function("sound_play_se3D")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se3D

    Command("Cmd_sound_12", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x80df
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
#original file addr: 0x80f5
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
#original file addr: 0x8102
    set_current_function("map_load_npc_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_npc_table

    Command("Cmd_map_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8118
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
#original file addr: 0x8142
    set_current_function("map_entry_jump")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_entry_jump

    Command("Cmd_map_2C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8158
    set_current_function("map_set_heal_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(52), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_heal_obj

    Command("Cmd_map_34", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x817d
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
#original file addr: 0x81a2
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
#original file addr: 0x81c3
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
#original file addr: 0x81de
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
#original file addr: 0x81f9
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
#original file addr: 0x8214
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
#original file addr: 0x822f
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
#original file addr: 0x8268
    set_current_function("chr_move_to_path")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(136), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_path

    Command("Cmd_characters_88", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82a1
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
#original file addr: 0x82b7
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
#original file addr: 0x82d7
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
#original file addr: 0x82f2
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
#original file addr: 0x8308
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
#original file addr: 0x8346
    set_current_function("btl_monster_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_create

    Command("Cmd_btl_11", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8362
    set_current_function("btl_monster_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_release

    Command("Cmd_btl_12", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8378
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
#original file addr: 0x83a2
    set_current_function("TALK_END")
    add_struct(
	id = 65,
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
#original file addr: 0x83eb
    set_current_function("SET_TALK_FLAG")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetTalkFlag', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SET_TALK_FLAG

    CallFunctionFromAnotherScript("system", "SetTalkFlag", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x840a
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
#original file addr: 0x8429
    set_current_function("EVENT_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions EVENT_END

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8450
    set_current_function("STOPPER_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperBegin', UNDEF(0x0)],
    )

#Instructions STOPPER_BEGIN

    CallFunctionFromAnotherScript("system", "OnStopperBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8468
    set_current_function("STOPPER_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperEnd', UNDEF(0x0)],
    )

#Instructions STOPPER_END

    CallFunctionFromAnotherScript("system", "OnStopperEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8480
    set_current_function("talk_entry")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions talk_entry

    Command("Cmd_event_1F", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x84a0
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
#original file addr: 0x84a9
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
#original file addr: 0x84c9
    set_current_function("event_load_anime_clip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

#Instructions event_load_anime_clip

    Command("Cmd_event_1E", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x84d6
    set_current_function("mes_popup_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_popup_pos

    Command("Cmd_text_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x84f1
    set_current_function("mes_popup_reset_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

#Instructions mes_popup_reset_pos

    Command("Cmd_text_05", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x84fe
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
#original file addr: 0x8523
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
#original file addr: 0x8543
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
#original file addr: 0x856d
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
#original file addr: 0x8583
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
#original file addr: 0x8595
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
#original file addr: 0x85a7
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
#original file addr: 0x85cc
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
#original file addr: 0x85fb
    set_current_function("effect_set_transform")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform

    Command("Cmd_unknown_5_04", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8643
    set_current_function("effect_set_transform_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_chr

    Command("Cmd_unknown_5_05", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x869a
    set_current_function("sound_play_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_bgm

    Command("Cmd_sound_1D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x86c9
    set_current_function("mapjump_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mapjump_open

    Command("Cmd_mapjump_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x86e4
    set_current_function("ui_chr_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chr_name_visual

    Command("Cmd_ui_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x870e
    set_current_function("ui_name_visual_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_name_visual_wait

    Command("Cmd_ui_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8724
    set_current_function("ui_map_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_map_name_visual

    Command("Cmd_ui_02", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8749
    set_current_function("ui_boss_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_boss_name_visual

    Command("Cmd_ui_09", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x876e
    set_current_function("ui_chapter_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chapter_name_visual

    Command("Cmd_ui_0A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x878e
    set_current_function("Init")
    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['t_npc_a0600', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(1), INT(-1), INT(0)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    CallFunction("map_load_npc_table", ['t_npc_a0600'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8833
    set_current_function("Reinit")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'rob0000', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-16.84600067138672), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(5.674999237060547), UNDEF(0x0), FLOAT(40.01899719238281), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'rob0001', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(-15.632999420166016), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.163000106811523), UNDEF(0x0), FLOAT(27.207000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19797), UNDEF(0x0), FLOAT(2.690999984741211), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(30.98999786376953), UNDEF(0x0), 'ビジュアル演出検証', UNDEF(0x0), 'chr9990', UNDEF(0x0), 'a0600.TK_Visualtest', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19797), UNDEF(0x0), FLOAT(2.690999984741211), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(30.98999786376953), UNDEF(0x0), FLOAT(337.9739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['HealObj', UNDEF(0x0), INT(0), UNDEF(0x0), INT(158), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'イーディス旧市街（一般テスト）')
    POP2(1)
    CallFunction("chr_create", [INT(40000), 'rob0000', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-16.84600067138672), FLOAT(1.0), FLOAT(5.674999237060547), FLOAT(40.01899719238281)])
    CallFunction("chr_set_flag", [INT(40000), INT(8)])
    Command("SetAnimation", [INT(40000), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_create", [INT(40001), 'rob0001', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(-15.632999420166016), FLOAT(0.0), FLOAT(5.163000106811523), FLOAT(27.207000732421875)])
    CallFunction("chr_create_joint_controller", [INT(40001), ''])
    CallFunction("chr_set_joint_scl", [INT(40001), '', FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("CreateChara", [INT(19797), FLOAT(2.690999984741211), FLOAT(0.04999999701976776), FLOAT(30.98999786376953), 'ビジュアル演出検証', 'chr9990', 'a0600.TK_Visualtest'])
    CallFunction("chr_set_pos", [INT(19797), FLOAT(2.690999984741211), FLOAT(0.04999999701976776), FLOAT(30.98999786376953), FLOAT(337.9739990234375)])
    CallFunction("map_set_heal_obj", ['HealObj', INT(0), INT(158), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8a1b
    set_current_function("CreateChara")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CreateChara

    CallFunction("chr_create", [LoadVar("PARAM_6"), LoadVar("PARAM_1"), '', INT(0)])
    CallFunction("chr_set_display_name", [LoadVar("PARAM_6"), LoadVar("PARAM_2")])
    CallFunction("chr_set_pos", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), INT(180)])
    CallFunction("chr_set_talk_event", [LoadVar("PARAM_6"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8aa6
    set_current_function("TK_Visualtest")
    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(9015), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Character name visuals', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Map name visuals', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Chapter Name Visuals', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Boss name visuals', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Play All', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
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
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-20.521995544433594), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.999000549316406), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-23.013999938964844), UNDEF(0x0), FLOAT(4.288000106811523), UNDEF(0x0), FLOAT(18.113998413085938), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.990997314453125), UNDEF(0x0), FLOAT(5.309000015258789), UNDEF(0x0), FLOAT(18.311996459960938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4010000228881836), UNDEF(0x0), FLOAT(109.573974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSit', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.990997314453125), UNDEF(0x0), FLOAT(5.309000015258789), UNDEF(0x0), FLOAT(18.311996459960938), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0639996528625488), UNDEF(0x0), FLOAT(105.74697875976562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '─ ─ Nice to meet you. ', UNDEF(0x0), INT(10), UNDEF(0x0), 'My name is Agnès Claudel.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'cvis1_c5001', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSitEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'I currently attend a school in the Auber District—', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.764999389648438), UNDEF(0x0), FLOAT(5.108999252319336), UNDEF(0x0), FLOAT(18.51799774169922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.545000076293945), UNDEF(0x0), FLOAT(-101.01699829101562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.764999389648438), UNDEF(0x0), FLOAT(5.229000091552734), UNDEF(0x0), FLOAT(18.51799774169922), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.017000198364258), UNDEF(0x0), FLOAT(-104.30099487304688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSitEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'cvis1_c0000', UNDEF(0x0), INT(1100), UNDEF(0x0), INT(540), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiSit', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "The name's Van. Van Arkride.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6389999389648438), UNDEF(0x0), FLOAT(1.1619997024536133), UNDEF(0x0), FLOAT(16.792999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.03399658203125), UNDEF(0x0), FLOAT(-47.33099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9569997787475586), UNDEF(0x0), FLOAT(0.8019998073577881), UNDEF(0x0), FLOAT(15.21999740600586), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.152000427246094), UNDEF(0x0), FLOAT(-40.503997802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'pvis_c0010', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.078000068664551), UNDEF(0x0), FLOAT(7.119998931884766), UNDEF(0x0), FLOAT(15.954998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2049999237060547), UNDEF(0x0), FLOAT(-18.711997985839844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.078000068664551), UNDEF(0x0), FLOAT(7.119998931884766), UNDEF(0x0), FLOAT(15.954998016357422), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.10199737548828), UNDEF(0x0), FLOAT(-50.175994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'pvis_c0010', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-10.234996795654297), UNDEF(0x0), FLOAT(2.116999626159668), UNDEF(0x0), FLOAT(12.203998565673828), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.291999816894531), UNDEF(0x0), FLOAT(3.2290000915527344), UNDEF(0x0), FLOAT(11.746997833251953), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(2.6399993896484375), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.00299835205078), UNDEF(0x0), FLOAT(-0.6719999313354492), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(0.7200000286102295), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.0970001220703125), UNDEF(0x0), FLOAT(-11.20699691772461), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'vis1_4000', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(1.2799997329711914), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.072999954223633), UNDEF(0x0), FLOAT(-52.07398986816406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.234999656677246), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.203998565673828), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-3.2919998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.746997833251953), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8980000019073486), UNDEF(0x0), FLOAT(1.6399998664855957), UNDEF(0x0), FLOAT(12.060997009277344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.714999198913574), UNDEF(0x0), FLOAT(-90.48397827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyotemae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '...Ummm...', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.310998916625977), UNDEF(0x0), FLOAT(1.5399999618530273), UNDEF(0x0), FLOAT(11.944999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1589999198913574), UNDEF(0x0), FLOAT(83.468994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'I just wanna make this clear.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "I didn't get caught up in the limited edition cake, ", UNDEF(0x0), INT(10), UNDEF(0x0), 'nice?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-10.234996795654297), UNDEF(0x0), FLOAT(2.116999626159668), UNDEF(0x0), FLOAT(12.203998565673828), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.291999816894531), UNDEF(0x0), FLOAT(3.2290000915527344), UNDEF(0x0), FLOAT(11.746997833251953), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(2.6399993896484375), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.00299835205078), UNDEF(0x0), FLOAT(-0.6719999313354492), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(0.7200000286102295), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.0970001220703125), UNDEF(0x0), FLOAT(-11.20699691772461), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'vis1_4010', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6429998874664307), UNDEF(0x0), FLOAT(1.2799997329711914), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.072999954223633), UNDEF(0x0), FLOAT(-52.07398986816406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.234999656677246), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.203998565673828), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-3.2919998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.746997833251953), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8980000019073486), UNDEF(0x0), FLOAT(1.6399998664855957), UNDEF(0x0), FLOAT(12.060997009277344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.714999198913574), UNDEF(0x0), FLOAT(-90.48397827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyotemae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '...Ummm...', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.310998916625977), UNDEF(0x0), FLOAT(1.5399999618530273), UNDEF(0x0), FLOAT(11.944999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1589999198913574), UNDEF(0x0), FLOAT(83.468994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'I just wanna make this clear.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "I didn't get caught up in the limited edition cake, ", UNDEF(0x0), INT(10), UNDEF(0x0), 'nice?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), 'mon1000', UNDEF(0x0), 'BT_AREA_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5030), UNDEF(0x0), 'event/evmon1000_00', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5031), UNDEF(0x0), 'event/evmon1000_01', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.20399475097656), UNDEF(0x0), FLOAT(8.00899887084961), UNDEF(0x0), FLOAT(17.446998596191406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.04899597167969), UNDEF(0x0), FLOAT(138.06500244140625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4670000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(25.805999755859375), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(17.8489990234375), UNDEF(0x0), FLOAT(104.031982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(25.044998168945312), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(19.02899932861328), UNDEF(0x0), FLOAT(78.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), FLOAT(34.34199523925781), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(17.11499786376953), UNDEF(0x0), FLOAT(270.98291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.20399475097656), UNDEF(0x0), FLOAT(8.493999481201172), UNDEF(0x0), FLOAT(17.446998596191406), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(51.37199401855469), UNDEF(0x0), FLOAT(47.89898681640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.880998611450195), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(34.34199523925781), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(17.11499786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1075), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(34.34199523925781), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(17.11499786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(5208), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.91899108886719), UNDEF(0x0), FLOAT(10.979999542236328), UNDEF(0x0), FLOAT(17.472000122070312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.910999298095703), UNDEF(0x0), FLOAT(157.22198486328125), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1539993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.75498962402344), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(16.86699676513672), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.650999069213867), UNDEF(0x0), FLOAT(94.12799072265625), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.793999671936035), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBark', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(17), UNDEF(0x0), INT(64980), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1042), UNDEF(0x0), INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.34999990463256836), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.093994140625), UNDEF(0x0), FLOAT(8.634998321533203), UNDEF(0x0), FLOAT(19.128997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8919999599456787), UNDEF(0x0), FLOAT(138.86798095703125), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0379996299743652), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.093994140625), UNDEF(0x0), FLOAT(8.634998321533203), UNDEF(0x0), FLOAT(19.128997802734375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.902999877929688), UNDEF(0x0), FLOAT(122.52099609375), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0379996299743652), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'bvis1_test', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.929999828338623), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(32.322998046875), UNDEF(0x0), FLOAT(170.87896728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Visualtest

    CallFunction("EVENT_BEGIN", [INT(9015)])

    Label("Loc_9")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Visuais de nome de personagem', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Visuais de nome de mapa', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Visuais de Nome do Capítulo', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Visuais de nome de chefe', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Tocar Tudo', INT(0)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_3", isfalse(LoadResult(0)))
    CallFunction("btl_monster_release", [INT(64980)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait'])
    JumpWhenFalse("Loc_4", or3(equal(LoadVar("VAR_0"), INT(0)), equal(LoadVar("VAR_0"), INT(1))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("chr_set_flag", [INT(1), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(114), INT(16)])
    CallFunction("chr_reset_flag", [INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(1), INT(2)])
    CallFunction("chr_reset_flag", [INT(114), INT(2)])
    CallFunction("chr_reset_flag", [INT(0), INT(1)])
    CallFunction("chr_reset_flag", [INT(1), INT(1)])
    CallFunction("chr_reset_flag", [INT(114), INT(1)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-20.521995544433594), FLOAT(4.271999359130859), FLOAT(17.999000549316406), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-23.013999938964844), FLOAT(4.288000106811523), FLOAT(18.113998413085938), FLOAT(90.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniSitWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait'])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(1), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("camera_lookat", [FLOAT(-21.990997314453125), FLOAT(5.309000015258789), FLOAT(18.311996459960938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4010000228881836), FLOAT(109.573974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(1), '#E[1]#M_2#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemuneSit'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-21.990997314453125), FLOAT(5.309000015258789), FLOAT(18.311996459960938), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.0639996528625488), FLOAT(105.74697875976562), FLOAT(-0.0), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), FLOAT(8.0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiSit'])
    CallFunction("wait", [FLOAT(2.0)])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '─ ─ Prazer em te conhecer. ', INT(10), 'Meu nome é Agnès Claudel.'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_chr_name_visual", [INT(4), 'cvis1_c5001', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(4)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemuneSitEnd'])
    CallFunction("chr_set_display_name", [INT(1), ''])
    Command("Cmd_text_06", [INT(1), '<#E[1]#M_0#B_0>', 'Atualmente, frequento uma escola no Distrito Auber—'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-20.764999389648438), FLOAT(5.108999252319336), FLOAT(18.51799774169922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.545000076293945), FLOAT(-101.01699829101562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-20.764999389648438), FLOAT(5.229000091552734), FLOAT(18.51799774169922), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.017000198364258), FLOAT(-104.30099487304688), FLOAT(-0.0), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.0), FLOAT(6.0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0#H[0]'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiSitEnd'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("ui_chr_name_visual", [INT(4), 'cvis1_c0000', INT(1100), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(4)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburiSit'])
    CallFunction("chr_set_display_name", [INT(0), ''])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Meu nome é Van. Van Arkride.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(1.0)])

    Label("Loc_4")

    JumpWhenFalse("Loc_5", or3(equal(LoadVar("VAR_0"), INT(0)), equal(LoadVar("VAR_0"), INT(2))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(1.6389999389648438), FLOAT(1.1619997024536133), FLOAT(16.792999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.03399658203125), FLOAT(-47.33099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(1.9569997787475586), FLOAT(0.8019998073577881), FLOAT(15.21999740600586), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.152000427246094), FLOAT(-40.503997802734375), FLOAT(-0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(35.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("ui_map_name_visual", [INT(1), 'pvis_c0010', INT(1), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.078000068664551), FLOAT(7.119998931884766), FLOAT(15.954998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.2049999237060547), FLOAT(-18.711997985839844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.078000068664551), FLOAT(7.119998931884766), FLOAT(15.954998016357422), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.10199737548828), FLOAT(-50.175994873046875), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(4), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("ui_map_name_visual", [INT(0), 'pvis_c0010', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", or3(equal(LoadVar("VAR_0"), INT(0)), equal(LoadVar("VAR_0"), INT(3))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("chr_set_flag", [INT(1), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(114), INT(16)])
    CallFunction("chr_reset_flag", [INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(1), INT(2)])
    CallFunction("chr_reset_flag", [INT(114), INT(2)])
    CallFunction("chr_reset_flag", [INT(0), INT(1)])
    CallFunction("chr_reset_flag", [INT(1), INT(1)])
    CallFunction("chr_reset_flag", [INT(114), INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-10.234996795654297), FLOAT(2.116999626159668), FLOAT(12.203998565673828), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.291999816894531), FLOAT(3.2290000915527344), FLOAT(11.746997833251953), FLOAT(90.0)])
    CallFunction("chr_face", [INT(1), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait'])
    CallFunction("chr_look_reset", [INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(2.6399993896484375), FLOAT(7.965000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.00299835205078), FLOAT(-0.6719999313354492), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(0.7200000286102295), FLOAT(7.965000152587891), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.0970001220703125), FLOAT(-11.20699691772461), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.0), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("ui_chapter_name_visual", [INT(11), 'vis1_4000', FLOAT(1.0)])
    CallFunction("wait", [INT(5)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(1.2799997329711914), FLOAT(7.965000152587891), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.072999954223633), FLOAT(-52.07398986816406), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(8), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-2.234999656677246), FLOAT(0.0), FLOAT(12.203998565673828), FLOAT(1.5), INT(1), INT(128)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-3.2919998168945312), FLOAT(0.0), FLOAT(11.746997833251953), FLOAT(1.5), INT(1), INT(128)])
    CallFunction("wait", [FLOAT(3.799999237060547)])
    CallFunction("camera_lookat", [FLOAT(-0.8980000019073486), FLOAT(1.6399998664855957), FLOAT(12.060997009277344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.714999198913574), FLOAT(-90.48397827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_wait_move", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyotemae'])
    Command("Cmd_text_06", [INT(1), '<#E[9]#M_2#B_0>', '...Humm...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_turn_to_chr", [INT(0), INT(1), INT(180), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-4.310998916625977), FLOAT(1.5399999618530273), FLOAT(11.944999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1589999198913574), FLOAT(83.468994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_turn", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Só quero deixar uma coisa clara.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeukase'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Eu não me empolguei com o bolo de edição limitada, ', INT(10), 'beleza?'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("chr_set_flag", [INT(1), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(114), INT(16)])
    CallFunction("chr_reset_flag", [INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(1), INT(2)])
    CallFunction("chr_reset_flag", [INT(114), INT(2)])
    CallFunction("chr_reset_flag", [INT(0), INT(1)])
    CallFunction("chr_reset_flag", [INT(1), INT(1)])
    CallFunction("chr_reset_flag", [INT(114), INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-10.234996795654297), FLOAT(2.116999626159668), FLOAT(12.203998565673828), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.291999816894531), FLOAT(3.2290000915527344), FLOAT(11.746997833251953), FLOAT(90.0)])
    CallFunction("chr_face", [INT(1), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait'])
    CallFunction("chr_look_reset", [INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(2.6399993896484375), FLOAT(7.965000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.00299835205078), FLOAT(-0.6719999313354492), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(0.7200000286102295), FLOAT(7.965000152587891), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.0970001220703125), FLOAT(-11.20699691772461), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.0), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("ui_chapter_name_visual", [INT(12), 'vis1_4010', FLOAT(1.0)])
    CallFunction("wait", [INT(5)])
    CallFunction("camera_lookat", [FLOAT(-0.6429998874664307), FLOAT(1.2799997329711914), FLOAT(7.965000152587891), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.072999954223633), FLOAT(-52.07398986816406), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(8), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-2.234999656677246), FLOAT(0.0), FLOAT(12.203998565673828), FLOAT(1.5), INT(1), INT(128)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-3.2919998168945312), FLOAT(0.0), FLOAT(11.746997833251953), FLOAT(1.5), INT(1), INT(128)])
    CallFunction("wait", [FLOAT(3.799999237060547)])
    CallFunction("camera_lookat", [FLOAT(-0.8980000019073486), FLOAT(1.6399998664855957), FLOAT(12.060997009277344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.714999198913574), FLOAT(-90.48397827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_wait_move", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyotemae'])
    Command("Cmd_text_06", [INT(1), '<#E[9]#M_2#B_0>', '...Humm...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_turn_to_chr", [INT(0), INT(1), INT(180), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-4.310998916625977), FLOAT(1.5399999618530273), FLOAT(11.944999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1589999198913574), FLOAT(83.468994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_turn", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Só quero deixar uma coisa clara.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeukase'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Eu não me empolguei com o bolo de edição limitada, ', INT(10), 'beleza?'])
    CallFunction("wait_prompt", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", or3(equal(LoadVar("VAR_0"), INT(0)), equal(LoadVar("VAR_0"), INT(4))))
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("btl_monster_create", [INT(64980), 'mon1000', 'BT_AREA_00_01'])
    CallFunction("event_entry_chr", [INT(64980), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(1), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(4)])
    CallFunction("chr_set_flag", [INT(64980), INT(4)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(114), INT(16)])
    CallFunction("chr_set_flag", [INT(64980), INT(16)])
    CallFunction("chr_reset_flag", [INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(1), INT(2)])
    CallFunction("chr_reset_flag", [INT(114), INT(2)])
    CallFunction("chr_set_flag", [INT(64980), INT(2)])
    CallFunction("chr_reset_flag", [INT(0), INT(1)])
    CallFunction("chr_reset_flag", [INT(1), INT(1)])
    CallFunction("chr_reset_flag", [INT(114), INT(1)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait'])
    CallFunction("effect_load", [INT(64980), INT(5030), 'event/evmon1000_00', INT(0)])
    CallFunction("effect_load", [INT(64980), INT(5031), 'event/evmon1000_01', INT(0)])
    CallFunction("camera_lookat", [FLOAT(34.20399475097656), FLOAT(8.00899887084961), FLOAT(17.446998596191406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(32.04899597167969), FLOAT(138.06500244140625), FLOAT(6.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4670000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(31.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(25.805999755859375), FLOAT(8.0), FLOAT(17.8489990234375), FLOAT(104.031982421875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(25.044998168945312), FLOAT(8.0), FLOAT(19.02899932861328), FLOAT(78.1669921875)])
    CallFunction("chr_set_pos", [INT(64980), FLOAT(34.34199523925781), FLOAT(8.0), FLOAT(17.11499786376953), FLOAT(270.98291015625)])
    CallFunction("camera_lookat", [FLOAT(34.20399475097656), FLOAT(8.493999481201172), FLOAT(17.446998596191406), INT(5), INT(1), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(51.37199401855469), FLOAT(47.89898681640625), FLOAT(6.0), INT(5), INT(1), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.880998611450195), INT(5), INT(1), INT(-1)])
    CallFunction("camera_fov", [FLOAT(37.0), INT(5), INT(1), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_play", [INT(64980), INT(5030), INT(16), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(64980), INT(16), FLOAT(34.34199523925781), FLOAT(8.0), FLOAT(17.11499786376953), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("sound_play_se3D", [INT(1075), INT(65535), FLOAT(1.0), INT(0), INT(0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(34.34199523925781), FLOAT(8.0), FLOAT(17.11499786376953), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("chr_reset_flag", [INT(64980), INT(2)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_bgm", [INT(5208), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(33.91899108886719), FLOAT(10.979999542236328), FLOAT(17.472000122070312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.910999298095703), FLOAT(157.22198486328125), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1539993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(33.75498962402344), FLOAT(11.535999298095703), FLOAT(16.86699676513672), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.650999069213867), FLOAT(94.12799072265625), FLOAT(-7.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.793999671936035), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.0), INT(3), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    Command("SetAnimation", [INT(64980), INT(2), 'AniEvBark'])
    CallFunction("wait_f", [INT(20)])
    CallFunction("effect_play", [INT(64980), INT(5031), INT(17), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(64980), INT(17), INT(64980), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Head', INT(3)])
    CallFunction("sound_play_se3D", [INT(1042), INT(64980), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.34999990463256836), FLOAT(0.34999990463256836), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("camera_fov", [FLOAT(34.0), FLOAT(0.5999999046325684), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(29.093994140625), FLOAT(8.634998321533203), FLOAT(19.128997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8919999599456787), FLOAT(138.86798095703125), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0379996299743652), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(29.093994140625), FLOAT(8.634998321533203), FLOAT(19.128997802734375), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.902999877929688), FLOAT(122.52099609375), FLOAT(-7.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0379996299743652), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(36.0), INT(4), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("ui_boss_name_visual", [INT(5), 'bvis1_test', INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_vibrate", [FLOAT(0.25), FLOAT(0.25), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_name_visual_wait", [INT(5)])
    CallFunction("wait", [INT(1)])

    Label("Loc_7")

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_8')

    Label("Loc_3")

    CallFunction("btl_monster_release", [INT(64980)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.929999828338623), FLOAT(-0.0), FLOAT(32.322998046875), FLOAT(170.87896728515625)])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait'])
    POP(4)
    JUMP('Loc_2')

    Label("Loc_8")

    POP(4)
    JUMP('Loc_9')

    Label("Loc_2")

    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb974
    set_current_function("NPCNatalia_setting")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'path_npc00', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions NPCNatalia_setting


    Label("Loc_11")

    JumpWhenFalse("Loc_10", INT(1))
    CallFunction("chr_move_to_path", [INT(65534), 'path_npc00', FLOAT(1.0), FLOAT(-1.0), INT(1), INT(0), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("chr_wait_move", [INT(65534)])
    JUMP('Loc_11')

    Label("Loc_10")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb9e1
    set_current_function("TK_Harry")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Harry

    CallFunction("flag", [INT(150)])
    JumpWhenFalse("Loc_12", isfalse(LoadResult(0)))
    CallFunction("TK_common_Harry_Mark_1st", [])
    CallFunction("SET_TALK_FLAG", [INT(150)])
    JUMP('Loc_13')

    Label("Loc_12")

    CallFunction("TK_common_Harry_Mark_gf", [])

    Label("Loc_13")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xba3f
    set_current_function("TK_Mark")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Mark

    CallFunction("flag", [INT(150)])
    JumpWhenFalse("Loc_14", isfalse(LoadResult(0)))
    CallFunction("TK_common_Harry_Mark_1st", [])
    JUMP('Loc_15')

    Label("Loc_14")

    CallFunction("TK_common_Harry_Mark_gf", [])

    Label("Loc_15")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xba88
    set_current_function("TK_common_Harry_Mark_1st")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Mark, look at this guy...!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'J, J, J. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), '<S5>Bicycle ahhhh...!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Nishish!\u3000Yesterday ', UNDEF(0x0), INT(10), UNDEF(0x0), 'my dad bought it for me!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "How about you, Mark, isn't that cool!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), "It's cool!\u3000It's so cool!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Hey Harry, try running ', UNDEF(0x0), INT(10), UNDEF(0x0), 'with me on it!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "Oh yeah!\u3000Here's a cool run on this guy at ", UNDEF(0x0), INT(10), UNDEF(0x0), 'Mark also has a ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'I wonder how that ...... thing rides? ', UNDEF(0x0), INT(10), UNDEF(0x0), 'I had to push it from my house to here. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Hey, Harry!\u3000Quickly, quickly~!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Oh, oh ......!\u3000Hold on a sec!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), "<K>(Haha ...... I think it's hard to ride a bike without", UNDEF(0x0), INT(10), UNDEF(0x0), 'proper ', UNDEF(0x0), INT(10), UNDEF(0x0), ' practice though ......)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>(Well, in the capital, it's growing, but ", UNDEF(0x0), INT(10), UNDEF(0x0), " there are still many who can't ride.)", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Mark, look at this guy...!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'J, J, J. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), '<S5>Bicycle ahhhh...!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Nishish!\u3000Yesterday ', UNDEF(0x0), INT(10), UNDEF(0x0), 'my dad bought it for me!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "How about you, Mark, isn't that cool!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), "It's cool!\u3000It's so cool!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Hey Harry, try running ', UNDEF(0x0), INT(10), UNDEF(0x0), 'with me on it!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "Oh yeah!\u3000Here's a cool run on this guy at ", UNDEF(0x0), INT(10), UNDEF(0x0), 'Mark also has a ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'I wonder how that ...... thing rides? ', UNDEF(0x0), INT(10), UNDEF(0x0), 'I had to push it from my house to here. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Hey, Harry!\u3000Quickly, quickly~!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Oh, oh ......!\u3000Hold on a sec!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), "<K>(Haha ...... I think it's hard to ride a bike without", UNDEF(0x0), INT(10), UNDEF(0x0), 'proper ', UNDEF(0x0), INT(10), UNDEF(0x0), ' practice though ......)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>(Well, in the capital, it's growing, but ", UNDEF(0x0), INT(10), UNDEF(0x0), " there are still many who can't ride.)", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_common_Harry_Mark_1st

    CallFunction("talk_entry", [INT(11050), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("talk_entry", [INT(11051), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("set_flag", [INT(11)])
    CallFunction("set_flag", [INT(10)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11050), 'AniEvGyuRyote'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11050), 'AniEvGyuRyoteEnd'])
    CallFunction("end_async", [])
    Command("SetAnimation", [INT(11050), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(11050), 'Mark, olha só esse cara...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), 'J, J, J. ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), '<S5>Bicicleta ahhhh...!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11050), INT(2), 'AniEvGyuRyoteEnd'])
    Command("Cmd_text_06", [INT(11050), 'Nishishi!\\u3000Ontem ', INT(10), 'meu pai comprou pra mim!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11050), 'E aí, Mark, não é legal?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), 'É legal!\\u3000É muito legal!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), 'Ei Harry, tenta correr ', INT(10), 'comigo nela!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11050), 'Ah, é!\\u3000Olha só essa corrida maneira nisso aqui ', INT(10), 'o Mark também tem um ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11050), 'Como será que essa ...... coisa anda? ', INT(10), 'Tive que empurrar lá de casa até aqui. ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), 'Ei, Harry!\\u3000Rápido, rápido~!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11050), 'Ah, oh ......!\\u3000Espera um pouco!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>(Haha ...... acho que é difícil andar de bicicleta sem', INT(10), 'treinar ', INT(10), ' direito, mas ......)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<K>(Bem, na capital está crescendo, mas ', INT(10), ' ainda tem muitos que não sabem andar.)'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(150)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbdd5
    set_current_function("TK_common_Harry_Mark_gf")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "I'm a fan of the bike! ", UNDEF(0x0), INT(10), UNDEF(0x0), 'Teach me how to ride a bike, please!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Oshikusha!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Aiyo, you two together ', UNDEF(0x0), INT(10), UNDEF(0x0), '1,000 mira per hour.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'Harry & Mark', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Gahn!\u3000Expensive ......', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Hahaha ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), "(That part doesn't change even if you're dealing with", UNDEF(0x0), INT(10), UNDEF(0x0), 'kids...)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), "I'm a fan of the bike! ", UNDEF(0x0), INT(10), UNDEF(0x0), 'Teach me how to ride a bike, please!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), 'Oshikusha!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Aiyo, you two together ', UNDEF(0x0), INT(10), UNDEF(0x0), '1,000 mira per hour.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), 'Harry & Mark', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), 'Gahn!\u3000Expensive ......', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Hahaha ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), "(That part doesn't change even if you're dealing with", UNDEF(0x0), INT(10), UNDEF(0x0), 'kids...)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_common_Harry_Mark_gf

    CallFunction("talk_entry", [INT(11050), INT(0), INT(0)])
    CallFunction("talk_entry", [INT(11051), INT(0), INT(0)])
    CallFunction("set_flag", [INT(11)])
    CallFunction("set_flag", [INT(10)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11050), 'AniEvGyuRyote'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11050), 'AniEvGyuRyoteEnd'])
    CallFunction("end_async", [])
    Command("SetAnimation", [INT(11050), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(11050), 'Eu adoro bicicleta! ', INT(10), 'Me ensina a andar de bicicleta, por favor!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), 'Deixa comigo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<K>Opa, pra vocês dois juntos, ', INT(10), 'são 1.000 mira por hora.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11050), INT(2), 'AniEvGyuRyoteEnd'])
    CallFunction("chr_set_display_name", [INT(11050), 'Harry & Mark'])
    Command("Cmd_text_06", [INT(11050), 'Gah!\\u3000Que caro ......', INT(7)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11050), ''])
    Command("Cmd_text_06", [INT(1), '<K>Hahaha ...... ', INT(10), '(Essa parte não muda mesmo lidando com', INT(10), 'crianças...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc01e
    set_current_function("TK_Hawker")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Phew, it's great to be able to relax ", UNDEF(0x0), INT(10), UNDEF(0x0), 'on a day when I have to go to work in the afternoon.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '...... yes, I bought Harry a ', UNDEF(0x0), INT(10), UNDEF(0x0), 'bike yesterday. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Well, did that guy ever ride a bike ......?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "It's my first time and I don't think so. ...... ", UNDEF(0x0), INT(10), UNDEF(0x0), "Hmmm, I'll have to go with you to practice one of", UNDEF(0x0), INT(10), UNDEF(0x0), 'these days.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "I haven't been able to play with Harry lately. ", UNDEF(0x0), INT(10), UNDEF(0x0), "He's been begging for it too ", UNDEF(0x0), INT(10), UNDEF(0x0), 'so I bought it for him. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Well, if this happens, I'll be hungry and ", UNDEF(0x0), INT(10), UNDEF(0x0), 'go with you somewhere to practice.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Hawker

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("flag", [INT(152)])
    JumpWhenFalse("Loc_16", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(65534), 'Ufa, é ótimo poder relaxar ', INT(10), 'num dia em que tenho que trabalhar à tarde.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '...... sim, comprei uma bicicleta ', INT(10), 'pro Harry ontem. ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Bem, será que aquele garoto já andou de bicicleta ......?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'É a primeira vez e acho que não. ...... ', INT(10), 'Hmmm, vou ter que ir com você praticar um', INT(10), 'desses dias.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_17')

    Label("Loc_16")

    Command("Cmd_text_06", [INT(65534), 'Não tenho conseguido brincar com o Harry ultimamente. ', INT(10), 'Ele também estava implorando por isso, ', INT(10), 'então comprei pra ele. ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Bem, se isso acontecer, vou ficar com fome e ', INT(10), 'ir com você em algum lugar praticar.'])
    CallFunction("wait_prompt", [])

    Label("Loc_17")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc18d
    set_current_function("TK_Natalia")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Oops, you are ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Oh, I'm sure it's the Resolution Office.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'And your daughter is ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'a very pretty girl.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Heehee. Thank you, Van.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>My name is Agnès. ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Starting today, I will be working part time at the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Arkride Solutions Office ', UNDEF(0x0), INT(10), UNDEF(0x0), '.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Oh, my gosh. I didn't know that! ", UNDEF(0x0), INT(10), UNDEF(0x0), "It's not easy for someone so young.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Actually, I, too, used to work for a quirky ', UNDEF(0x0), INT(10), UNDEF(0x0), 'consulting firm until recently.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'I was so good at it that I was called a "legend of the', UNDEF(0x0), INT(10), UNDEF(0x0), '8th ward" ', UNDEF(0x0), INT(10), UNDEF(0x0), 'and was very busy every day!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Th-There is?!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>I don't think so. ...... ", UNDEF(0x0), INT(10), UNDEF(0x0), 'You believe too easily.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>The old lady just hurt her ', UNDEF(0x0), INT(10), UNDEF(0x0), 'back the other day, take care of it.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Ugh, I hate it. ', UNDEF(0x0), INT(10), UNDEF(0x0), 'But thanks a lot.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>(Uh, uh, ...... were you lying? ......?)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>(Good grief, what a long way to go.)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Ugh, I hate it. ', UNDEF(0x0), INT(10), UNDEF(0x0), 'But thanks a lot.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "I'd be happy to talk to you again. ♪", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Haha, yes ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Thank you for your time as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Natalia

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("flag", [INT(153)])
    JumpWhenFalse("Loc_18", isfalse(LoadResult(0)))
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Opa, você é ......'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Ah, com certeza é do Escritório de Soluções.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'E sua filha é ...... ', INT(10), 'uma garota muito bonita.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Hihi. Obrigada, Van.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>Meu nome é Agnès. ', INT(10), 'A partir de hoje, vou trabalhar meio período no', INT(10), 'Escritório de Soluções Arkride ', INT(10), '.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Nossa, meu Deus. Eu não sabia disso! ', INT(10), 'Não é fácil pra alguém tão jovem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Na verdade, eu também trabalhava numa firma de ', INT(10), 'consultoria peculiar até pouco tempo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Eu era tão boa que me chamavam de "lenda do', INT(10), '8º distrito" ', INT(10), 'e vivia ocupada todo dia!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>S-Sério?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Acho que não. ...... ', INT(10), 'Você acredita muito fácil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<K>A velhinha machucou as costas ', INT(10), 'outro dia, cuida disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Aff, eu odeio isso. ', INT(10), 'Mas muito obrigada.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>(Uh, uh, ...... você estava mentindo? ......?)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>(Minha nossa, que longo caminho pela frente.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("SET_TALK_FLAG", [INT(153)])
    JUMP('Loc_19')

    Label("Loc_18")

    Command("Cmd_text_06", [INT(65534), 'Aff, eu odeio isso. ', INT(10), 'Mas muito obrigada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Vou adorar falar com você de novo. ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Haha, sim ...... ', INT(10), 'Obrigado pelo seu tempo também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])

    Label("Loc_19")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc5ea
    set_current_function("TK_Monique")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(154), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Edith's Old Town: ...... ", UNDEF(0x0), INT(10), UNDEF(0x0), 'I think I might like it here, too, for its flavor.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'These narrow alleys are so historic ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'I bet the streets are still the same as they were during', UNDEF(0x0), INT(10), UNDEF(0x0), 'the democratic revolution.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "...... Yeah, let's take a pretty picture and collect it.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'When you get into photography, ', UNDEF(0x0), INT(10), UNDEF(0x0), 'you want to take all kinds of pictures.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Hmmm, while I'm in the capital ", UNDEF(0x0), INT(10), UNDEF(0x0), "I'll have to visit all the places I want to see ......!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Monique

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("flag", [INT(154)])
    JumpWhenFalse("Loc_20", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(65534), 'Cidade Velha de Edith: ...... ', INT(10), 'Acho que vou gostar daqui também, pelo clima.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Esses becos estreitos são tão históricos ...... ', INT(10), 'Aposto que as ruas continuam iguais a quando foi', INT(10), 'a revolução democrática.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '...... É, vamos tirar uma foto bonita pra guardar.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_21')

    Label("Loc_20")

    Command("Cmd_text_06", [INT(65534), 'Quando você entra na fotografia, ', INT(10), 'quer tirar todo tipo de foto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Hmmm, enquanto estiver na capital ', INT(10), 'tenho que visitar todos os lugares que quero ver ......!'])
    CallFunction("wait_prompt", [])

    Label("Loc_21")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc720
    set_current_function("TK_Gin")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(155), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'The latest issue of Tyrell Times, 100 Mira.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Hurry up, I don't have time for this.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Phew, still not very friendly... ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>One copy of Tyrell Times and ', UNDEF(0x0), INT(10), UNDEF(0x0), '...... and Van will also buy Candy ', UNDEF(0x0), INT(10), UNDEF(0x0), ', right ......?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Excuse me old lady, ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Is there any new flavor out there?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "There's ......, vanilla mint flavor 20 mira.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>What's up with that?\u3000How the hell did you figure out", UNDEF(0x0), INT(10), UNDEF(0x0), 'my ', UNDEF(0x0), INT(10), UNDEF(0x0), 'new taste check (routine)!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), "<K>Let's see, that ...... ", UNDEF(0x0), INT(10), UNDEF(0x0), 'is my duty as a part-timer.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Did we inconvenience you? ......?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>That's not what I'm talking about. ......", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(65000), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "What's all this mess? ", UNDEF(0x0), INT(10), UNDEF(0x0), "If you're going to buy, get on with it. ......", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Sorry, sorry. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>Hey, I'll let you do that.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(155), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(156), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Don't make too many young women cry, okay?", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), "<K>I'm telling you, that's not what I'm talking about,", UNDEF(0x0), INT(10), UNDEF(0x0), 'okay?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>(Ha ha ha ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'something is being misunderstood ......?)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(156), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Well, I don't have time for this.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Don't mess around. ", UNDEF(0x0), INT(10), UNDEF(0x0), "If you're going to buy something, do it quickly. ......", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Gin

    CallFunction("flag", [INT(155)])
    JumpWhenFalse("Loc_22", isfalse(LoadResult(0)))
    CallFunction("talk_entry", [INT(65534), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), 'A última edição do Tyrell Times, 100 Mira.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Anda logo, não tenho tempo pra isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Ufa, continua não muito amigável... ......'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Um exemplar do Tyrell Times e ', INT(10), '...... e o Van também vai comprar Doce ', INT(10), ', né ......?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>Com licença, senhora, ', INT(10), 'Tem algum sabor novo por aí?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Tem ......, sabor menta com baunilha, 20 mira.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Como assim?\\u3000Como diabos você descobriu', INT(10), 'minha ', INT(10), 'rotina de checar novidades!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Vejamos, isso ...... ', INT(10), 'é meu dever como funcionária de meio período.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>Incomodamos você? ......?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Não é disso que eu tô falando. ......'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(65534), INT(65000), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Que bagunça é essa? ', INT(10), 'Se vai comprar, anda logo com isso. ......'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(65534), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(65534), FLOAT(0.2999999523162842)])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Foi mal, foi mal. ......'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Ei, vou deixar você fazer isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(155)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.2999999523162842)])
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("flag", [INT(156)])
    JumpWhenFalse("Loc_24", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Não faça muitas garotas chorarem, tá bom?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Eu tô te falando, não é disso que se trata,', INT(10), 'tá?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>(Ha ha ha ...... ', INT(10), 'algo está sendo mal interpretado ......?)'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(156)])
    JUMP('Loc_23')

    Label("Loc_24")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), 'Bem, eu não tenho tempo pra isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Não fica de enrolação. ', INT(10), 'Se vai comprar algo, faça logo. ......'])
    CallFunction("wait_prompt", [])

    Label("Loc_23")

    CallFunction("mes_popup_reset_pos", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcd1a
    set_current_function("TK_Sheena")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(157), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Oh, Mr. Van ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Umm, hi ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '...... that way are you ......?', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Yeah, at our new part-time job.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>My name is Agnès Claudel. ', UNDEF(0x0), INT(10), UNDEF(0x0), "It's nice to meet you.", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<S5>Agnès!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Yeah, yeah ...... yes, but ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Here it is, here it is: ......! ', UNDEF(0x0), INT(10), UNDEF(0x0), "Just now I'm rereading ", UNDEF(0x0), INT(10), UNDEF(0x0), 'the novel "Agnès in the Sunny Pool"!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "Isn't that the same name as its protagonist~!", UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>Well, some years ago ', UNDEF(0x0), INT(10), UNDEF(0x0), 'a book like that was popular.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>Haha, I miss it. ...... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'I used to love reading it too.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>The main character, Agnès, is not very friendly, but', UNDEF(0x0), INT(10), UNDEF(0x0), "she's ", UNDEF(0x0), INT(10), UNDEF(0x0), 'strong and cool ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>The sad ending is also something that stays with you ', UNDEF(0x0), INT(10), UNDEF(0x0), '......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Oh, yeah!\u3000And I can\'t get enough of this "Wizard" ', UNDEF(0x0), INT(10), UNDEF(0x0), 'setting, or ......!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Mwah!\u3000I love these ', UNDEF(0x0), INT(10), UNDEF(0x0), 'stories that are a bit mysterious!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Because there is a lot of room for imagination! ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Maybe even a different ending. ......!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<K>(Hmmm, I think I just flipped a switch at ', UNDEF(0x0), INT(10), UNDEF(0x0), '.)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<K>(Haha ...... I thought she was a quiet girl, but ', UNDEF(0x0), INT(10), UNDEF(0x0), 'she seems to be a pretty passionate type.)', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(157), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "I'm sorry. ", UNDEF(0x0), INT(10), UNDEF(0x0), 'When it comes to my favorite novels, ', UNDEF(0x0), INT(10), UNDEF(0x0), 'I just get so passionate about them. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), "But that's okay! ", UNDEF(0x0), INT(10), UNDEF(0x0), 'A great novel is a great novel!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Huh, I wish I could have lived ', UNDEF(0x0), INT(10), UNDEF(0x0), 'in a story like this!', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Sheena

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("flag", [INT(157)])
    JumpWhenFalse("Loc_25", isfalse(LoadResult(0)))
    CallFunction("chr_look_chr", [INT(65534), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(65534), 'Ah, Sr. Van ...... ', INT(10), 'Humm, oi ......'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(65534), INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(65534), '...... por aquele lado você ......?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>É, no nosso novo trabalho de meio período.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Meu nome é Agnès Claudel. ', INT(10), 'Prazer em te conhecer.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), '<S5>Agnès!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>É, é ...... sim, mas ......'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Aqui está, aqui está: ......! ', INT(10), 'Agora mesmo estou relendo ', INT(10), 'o romance "Agnès na Piscina Ensolarada"!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Não é o mesmo nome da protagonista~!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>Bem, alguns anos atrás ', INT(10), 'um livro assim foi popular.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>Haha, que saudade. ...... ', INT(10), 'Eu também adorava ler isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>A personagem principal, Agnès, não é muito amigável, mas', INT(10), 'ela é ', INT(10), 'forte e legal ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<K>O final triste também é algo que marca você ', INT(10), '......'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    Command("Cmd_text_06", [INT(65534), 'Ah, é!\\u3000E eu não me canso dessa ambientação de "Mago" ', INT(10), ', ou ......!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Mwah!\\u3000Eu amo essas ', INT(10), 'histórias que são meio misteriosas!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Porque tem muito espaço pra imaginação! ', INT(10), 'Talvez até um final diferente. ......!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(0), '<K>(Hmmm, acho que acabei de ligar uma chavinha na ', INT(10), '.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_pos", [INT(500), INT(800)])
    Command("Cmd_text_06", [INT(1), '<K>(Haha ...... achei que ela fosse uma garota quieta, mas ', INT(10), 'parece ser do tipo bem apaixonada.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(65534), FLOAT(0.2999999523162842)])
    CallFunction("SET_TALK_FLAG", [INT(157)])
    JUMP('Loc_26')

    Label("Loc_25")

    Command("Cmd_text_06", [INT(65534), 'Desculpa. ', INT(10), 'Quando se trata dos meus romances favoritos, ', INT(10), 'eu acabo me empolgando demais. ......'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Mas tá tudo bem! ', INT(10), 'Um ótimo romance é um ótimo romance!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), 'Ah, queria que eu pudesse ter vivido ', INT(10), 'numa história assim!'])
    CallFunction("wait_prompt", [])

    Label("Loc_26")

    CallFunction("mes_popup_reset_pos", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd246
    set_current_function("TK_common_2_setting")
#Instructions TK_common_2_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd24f
    set_current_function("TK_common_3_setting")
#Instructions TK_common_3_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd258
    set_current_function("TK_common_18_setting")
#Instructions TK_common_18_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd261
    set_current_function("TK_common_19_setting")
#Instructions TK_common_19_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd26a
    set_current_function("TK_common_21_setting")
#Instructions TK_common_21_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd273
    set_current_function("TK_common_22_setting")
#Instructions TK_common_22_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd27c
    set_current_function("Gaya_00")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Hey, did you hear that?', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_00

    Command("Cmd_text_0C", [INT(65534), 'Ei, você ouviu isso?'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("mes_message_close", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd2c7
    set_current_function("Gaya_01")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), INT(65534), UNDEF(0x0), 'I just washed it yesterday. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_01

    Command("Cmd_text_0C", [INT(65534), 'Acabei de lavar ontem. ......'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("mes_message_close", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd312
    set_current_function("Gaya_02")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), INT(65534), UNDEF(0x0), 'You can relax today.', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_02

    Command("Cmd_text_0C", [INT(65534), 'Pode relaxar hoje.'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("mes_message_close", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd35d
    set_current_function("Gaya_03")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), INT(65534), UNDEF(0x0), "I don't know what to do: ......", UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_03

    Command("Cmd_text_0C", [INT(65534), 'Não sei o que fazer: ......'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("mes_message_close", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd3a8
    set_current_function("Gaya_04")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Things have been crazy lately. ......', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_04

    Command("Cmd_text_0C", [INT(65534), 'As coisas estão loucas ultimamente. ......'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("mes_message_close", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd3f3
    set_current_function("EV_MapJump")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MapJump

    CallFunction("STOPPER_BEGIN", [])
    CallFunction("map_entry_jump", [LoadVar("PARAM_0")])
    CallFunction("mapjump_open", [INT(1), INT(1)])
    CallFunction("STOPPER_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()