from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "basketball",
	varin= [['mg_basketball_ball_x', UNDEF(0x0)],['mg_basketball_ball_y', UNDEF(0x0)],['mg_basketball_ball_z', UNDEF(0x0)],['pg_player_chr_id1', UNDEF(0x0)],['pg_player_chr_id2', UNDEF(0x0)],['pg_enemy_id1', UNDEF(0x0)],['pg_enemy_id2', UNDEF(0x0)],['is_first', UNDEF(0x0)],['is_played_enemy_voice', UNDEF(0x0)],['gallery_chrid0', UNDEF(0x0)],['gallery_chrid1', UNDEF(0x0)],['gallery_chrid2', UNDEF(0x0)],['party_list00', UNDEF(0x0)],['party_list01', UNDEF(0x0)],['party_list02', UNDEF(0x0)],['party_list03', UNDEF(0x0)],['party_list04', UNDEF(0x0)],['party_list05', UNDEF(0x0)],['party_list06', UNDEF(0x0)],['party_list07', UNDEF(0x0)],['party_list08', UNDEF(0x0)],['party_list09', UNDEF(0x0)],['party_list10', UNDEF(0x0)],['party_list11', UNDEF(0x0)],['party_list12', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "Demo",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Draw",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GetChrJumpHeight",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GetEnemyID",
	input_args  = [UNDEF(0x1)],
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
	name= "LoseAnime1on1",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LoseAnime2on2",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnGameMenu",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnManual",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnPartnerPosition",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnPlay",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnPrePlay",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnResult",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnSelectCharaMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnSetup",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnStartDemo",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnTutorial",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PadVibrate",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PartyChrListUp",
	input_args  = [UNDEF(0x5), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayGalleryApplause",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceLose",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceMiss",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceStartCall",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceStartEnemy",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceStartRespons",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceSuccsess",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayVoiceWin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Release",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ResetChara",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ResetChrFlag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter",
	input_args  = [UNDEF(0x5), UNDEF(0x5), UNDEF(0x5), UNDEF(0x5)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter_GetChrLF",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter_MenuItem",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter_ResetAllChrLF",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter_ResetChrLF",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectCharacter_SelectPlayer",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x5), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SelectRandomGallaryChr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetChrFlag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetChrPos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetDof",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetShootBallStartPosition",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "StopGalleryApplause",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SwapChrid",
	input_args  = [UNDEF(0x5), UNDEF(0x5)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "WinAnime1on1",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "WinAnime2on2",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "YesNoMenu",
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
	name= "camera_follow_chr_reset",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "camera_stop",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_look_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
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
	name= "chr_release_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to_fit_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(3)],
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
	name= "effect_stop",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), FLOAT(0.0)],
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
	name= "event_get_id",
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
	name= "game_update_achieve",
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
	name= "map_get_current_place_id",
	input_args  = [],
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
	name= "menu_disable_item",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_reset_coordinate",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "pad_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_check_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "reset_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "screen_dof_set_focus_camera_look",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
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
	name= "sound_play_bgm_table",
	input_args  = [UNDEF(0x1)],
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
	name= "sound_play_se3D",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)],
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
	name= "sound_wait_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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

#-------------------------
#original file addr: 0xa938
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
#original file addr: 0xa94a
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
#original file addr: 0xa960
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
#original file addr: 0xa976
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
#original file addr: 0xa991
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
#original file addr: 0xa9a7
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
#original file addr: 0xa9bd
    set_current_function("reset_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag_range

    Command("Cmd_system_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa9d8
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
#original file addr: 0xa9f3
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
#original file addr: 0xaa0e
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
#original file addr: 0xaa33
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
#original file addr: 0xaa53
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
#original file addr: 0xaa6e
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
#original file addr: 0xaa93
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
#original file addr: 0xaab8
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
#original file addr: 0xaace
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
#original file addr: 0xaaf3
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
#original file addr: 0xab18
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
#original file addr: 0xab2e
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
#original file addr: 0xab49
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
#original file addr: 0xab56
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
#original file addr: 0xab8f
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
#original file addr: 0xabe6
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
#original file addr: 0xac01
    set_current_function("pad_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(7), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions pad_vibrate

    Command("Cmd_unknown_2_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac2b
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
#original file addr: 0xac41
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
#original file addr: 0xac4e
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
#original file addr: 0xac65
    set_current_function("map_get_current_place_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

#Instructions map_get_current_place_id

    Command("Cmd_map_09", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac6e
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
#original file addr: 0xac80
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
#original file addr: 0xac96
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
#original file addr: 0xacad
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
#original file addr: 0xacce
    set_current_function("chr_release_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_release_animeclip_by_anifunc

    Command("Cmd_characters_26", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xacef
    set_current_function("chr_set_look_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_look_ik_influence

    Command("Cmd_characters_41", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad0f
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
#original file addr: 0xad2f
    set_current_function("chr_move_to_chr_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(68), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_chr_pos

    Command("Cmd_characters_44", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad68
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
#original file addr: 0xad83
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
#original file addr: 0xada3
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
#original file addr: 0xadb9
    set_current_function("chr_turn_to_fit_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(147), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_fit_chr

    Command("Cmd_characters_93", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xade8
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
#original file addr: 0xadfa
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
#original file addr: 0xae11
    set_current_function("party_check_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_check_flag

    Command("Cmd_party_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae2d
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
#original file addr: 0xae66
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
#original file addr: 0xae9a
    set_current_function("camera_follow_chr_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_reset

    Command("Cmd_camera_21", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaeb0
    set_current_function("event_get_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

#Instructions event_get_id

    Command("Cmd_event_27", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaeb9
    set_current_function("mes_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_coordinate

    Command("Cmd_text_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaede
    set_current_function("mes_reset_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

#Instructions mes_reset_coordinate

    Command("Cmd_text_0B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaeeb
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
#original file addr: 0xaf10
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
#original file addr: 0xaf30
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
#original file addr: 0xaf5a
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
#original file addr: 0xaf70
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
#original file addr: 0xaf82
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
#original file addr: 0xaf94
    set_current_function("menu_disable_item")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_disable_item

    Command("Cmd_menu_06", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xafaf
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
#original file addr: 0xafca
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
#original file addr: 0xafdc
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
#original file addr: 0xb00b
    set_current_function("effect_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_stop

    Command("Cmd_unknown_5_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb030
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
#original file addr: 0xb078
    set_current_function("sound_wait_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_wait_voice

    Command("Cmd_sound_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb093
    set_current_function("sound_play_bgm_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_bgm_table

    Command("Cmd_sound_28", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0a9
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
#original file addr: 0xb0bf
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
#original file addr: 0xb0df
    set_current_function("screen_dof_set_focus_camera_look")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_camera_look

    Command("Cmd_unknown_8_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0fa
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
#original file addr: 0xb11f
    set_current_function("game_update_achieve")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_update_achieve

    Command("Cmd_achievements_21", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb180
    set_current_function("Init")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", INT(65535))
    STORE32(3)
    AssignVar("VAR_0", INT(65535))
    STORE32(4)
    AssignVar("VAR_0", INT(0))
    STORE32(5)
    AssignVar("VAR_0", INT(0))
    STORE32(6)
    AssignVar("VAR_0", INT(0))
    STORE32(7)
    AssignVar("VAR_0", INT(0))
    STORE32(8)
    CallFunction("chr_is_exist", [INT(65000)])
    JumpWhenFalse("Loc_0", LoadResult(0))
    CallFunction("chr_set_flag", [INT(65000), INT(2)])

    Label("Loc_0")

    CallFunction("chr_is_exist", [INT(65001)])
    JumpWhenFalse("Loc_1", LoadResult(0))
    CallFunction("chr_set_flag", [INT(65001), INT(2)])

    Label("Loc_1")

    CallFunction("chr_is_exist", [INT(65002)])
    JumpWhenFalse("Loc_2", LoadResult(0))
    CallFunction("chr_set_flag", [INT(65002), INT(2)])

    Label("Loc_2")

    CallFunction("chr_is_exist", [INT(65003)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    CallFunction("chr_set_flag", [INT(65003), INT(2)])

    Label("Loc_3")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb2d4
    set_current_function("Release")
    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions Release

    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("map_get_current_place_id", [])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("sound_play_bgm_table", [LoadVar("VAR_0")])
    CallFunction("camera_stop", [INT(-1)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(802))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_6")

    JumpWhenFalse("Loc_4", loweroreq(LoadVar("VAR_1"), INT(810)))
    CallFunction("chr_is_exist", [LoadVar("VAR_1")])
    JumpWhenFalse("Loc_5", LoadResult(0))
    CallFunction("chr_release", [LoadVar("VAR_1")])

    Label("Loc_5")

    AssignVar("VAR_2", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JUMP('Loc_6')

    Label("Loc_4")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xb3a6
    set_current_function("SetShootBallStartPosition")
#Instructions SetShootBallStartPosition

    JumpWhenFalse("Loc_7", isfalse(LoadVar("PARAM_0")))
    AssignVar("VAR_1", FLOAT(0.0))
    STORE32(0)
    AssignVar("VAR_1", FLOAT(1.7100000381469727))
    STORE32(1)
    AssignVar("VAR_1", FLOAT(0.5799999237060547))
    STORE32(2)
    JUMP('Loc_8')

    Label("Loc_7")

    AssignVar("VAR_1", FLOAT(-0.07499998807907104))
    STORE32(0)
    AssignVar("VAR_1", FLOAT(2.59999942779541))
    STORE32(1)
    AssignVar("VAR_1", FLOAT(0.9199998378753662))
    STORE32(2)

    Label("Loc_8")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb41b
    set_current_function("ResetChara")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions ResetChara

    CallFunction("chr_look_reset", [INT(65534), FLOAT(0.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb445
    set_current_function("OnSelectCharaMenu")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions OnSelectCharaMenu

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(-1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(-1))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("SelectCharacter", [LoadInt(-32), LoadInt(-24), LoadInt(-32), LoadInt(-24)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_9", LoadVar("VAR_4"))
    AssignVar("VAR_5", LoadVar("VAR_0"))
    STORE32(3)
    AssignVar("VAR_5", LoadVar("VAR_1"))
    STORE32(4)
    CallFunction("GetEnemyID", [LoadVar("VAR_2")])
    AssignVar("VAR_5", LoadResult(0))
    STORE32(5)
    CallFunction("GetEnemyID", [LoadVar("VAR_3")])
    AssignVar("VAR_5", LoadResult(0))
    STORE32(6)

    Label("Loc_9")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0xb539
    set_current_function("OnSetup")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = ['c1401', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-2.1999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(195), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions OnSetup

    CallFunction("SwapChrid", [LoadInt(-20), LoadInt(-20)])
    CallFunction("map_check_name", ['c1401'])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("event_get_id", [])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_3"), equal(LoadResult(0), INT(5002))))
    CallFunction("begin_async", [INT(0)])
    CallFunction("end_async", [])
    AssignVar("VAR_3", INT(65535))
    STORE32(9)
    AssignVar("VAR_3", INT(65535))
    STORE32(10)
    AssignVar("VAR_3", INT(65535))
    STORE32(11)
    CallFunction("SelectRandomGallaryChr", [LoadVar("PARAM_0"), Load32(9), Load32(10), Load32(11)])
    AssignVar("VAR_3", LoadResult(0))
    STORE32(9)
    CallFunction("SelectRandomGallaryChr", [LoadVar("PARAM_0"), Load32(9), Load32(10), Load32(11)])
    AssignVar("VAR_3", LoadResult(0))
    STORE32(10)
    CallFunction("SelectRandomGallaryChr", [LoadVar("PARAM_0"), Load32(9), Load32(10), Load32(11)])
    AssignVar("VAR_3", LoadResult(0))
    STORE32(11)
    CallFunction("SetChrPos", [Load32(9), INT(796), FLOAT(-2.1999998092651367), FLOAT(0.0), FLOAT(5.0), INT(160)])
    CallFunction("SetChrPos", [Load32(10), INT(796), FLOAT(-1.5), FLOAT(0.0), FLOAT(4.5), INT(170)])
    CallFunction("SetChrPos", [Load32(11), INT(796), FLOAT(1.5), FLOAT(0.0), FLOAT(4.5), INT(195)])
    CallFunction("chr_reset_flag", [Load32(9), INT(2)])
    CallFunction("chr_reset_flag", [Load32(10), INT(2)])
    CallFunction("chr_reset_flag", [Load32(11), INT(2)])

    Label("Loc_10")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb76c
    set_current_function("SelectRandomGallaryChr")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions SelectRandomGallaryChr

    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(1)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(2)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(3)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(6)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(4)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(10)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(17)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(18)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(11)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(9)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(19)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(12)])
    CallFunction("PartyChrListUp", [LoadInt(-16), INT(116)])
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(65535))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    JumpWhenFalse("Loc_11", LoadVar("VAR_4"))

    Label("Loc_27")

    JumpWhenFalse("Loc_11", INT(1))
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("rand", [INT(0), subtract(LoadVar("VAR_4"), INT(1))])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", LoadVar("VAR_6"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_12", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_13", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_14", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_15", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_16", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_17", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_18", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_19", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_20", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_21", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_22", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_23", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_24", equal(LoadResult(0), INT(12)))
    JUMP('Loc_25')

    Label("Loc_12")

    AssignVar("VAR_7", Load32(12))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_13")

    AssignVar("VAR_7", Load32(13))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_14")

    AssignVar("VAR_7", Load32(14))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_15")

    AssignVar("VAR_7", Load32(15))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_16")

    AssignVar("VAR_7", Load32(16))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_17")

    AssignVar("VAR_7", Load32(17))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_18")

    AssignVar("VAR_7", Load32(18))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_19")

    AssignVar("VAR_7", Load32(19))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_20")

    AssignVar("VAR_7", Load32(20))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_21")

    AssignVar("VAR_7", Load32(21))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_22")

    AssignVar("VAR_7", Load32(22))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_23")

    AssignVar("VAR_7", Load32(23))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_24")

    AssignVar("VAR_7", Load32(24))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_25')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", or2(or2(or2(nonequal(LoadVar("VAR_5"), LoadVar("PARAM_3")), nonequal(LoadVar("VAR_5"), LoadVar("PARAM_2"))), nonequal(LoadVar("VAR_5"), LoadVar("PARAM_1"))), nonequal(LoadVar("VAR_5"), LoadVar("PARAM_0"))))
    POP(4)
    JUMP('Loc_11')

    Label("Loc_26")

    POP(4)
    JUMP('Loc_27')

    Label("Loc_11")

    AssignVar("VAR_6", LoadVar("VAR_5"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb5a
    set_current_function("PartyChrListUp")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PartyChrListUp

    CallFunction("chr_is_exist", [LoadVar("PARAM_0")])
    JumpWhenFalse("Loc_28", LoadResult(0))
    AssignVar("VAR_2", LoadVar2("PARAM_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_29", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_30", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_31", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_32", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_33", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_34", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_35", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_36", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_37", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_38", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_39", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_40", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_41", equal(LoadResult(0), INT(12)))
    JUMP('Loc_42')

    Label("Loc_29")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(12)
    JUMP('Loc_42')

    Label("Loc_30")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(13)
    JUMP('Loc_42')

    Label("Loc_31")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(14)
    JUMP('Loc_42')

    Label("Loc_32")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(15)
    JUMP('Loc_42')

    Label("Loc_33")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(16)
    JUMP('Loc_42')

    Label("Loc_34")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(17)
    JUMP('Loc_42')

    Label("Loc_35")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(18)
    JUMP('Loc_42')

    Label("Loc_36")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(19)
    JUMP('Loc_42')

    Label("Loc_37")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(20)
    JUMP('Loc_42')

    Label("Loc_38")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(21)
    JUMP('Loc_42')

    Label("Loc_39")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(22)
    JUMP('Loc_42')

    Label("Loc_40")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(23)
    JUMP('Loc_42')

    Label("Loc_41")

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    STORE32(24)
    JUMP('Loc_42')

    Label("Loc_42")

    AssignVar("VAR_2", add(LoadVar2("PARAM_1"), INT(1)))
    WriteAtIndex("VAR_2", index="PARAM_1")

    Label("Loc_28")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbd49
    set_current_function("OnGameMenu")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(791), UNDEF(0x0), INT(796), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.10999998450279236), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniMgBasketStand', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.24699997901916504), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(-0.32899999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(-3.6440000534057617), UNDEF(0x0), FLOAT(212.40496826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7179994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions OnGameMenu

    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("map_get_current_place_id", [])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("sound_play_bgm_table", [LoadVar("VAR_3")])
    AssignVar("VAR_4", INT(0))
    STORE32(8)
    CallFunction("chr_move_to_chr_pos", [INT(791), INT(796), FLOAT(0.5), FLOAT(0.10999998450279236), FLOAT(0.5), INT(0), INT(0), INT(65536)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("wait_f", [INT(1)])
    JumpWhenFalse("Loc_43", LoadVar("PARAM_2"))
    JUMP('Loc_44')

    Label("Loc_43")

    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_1"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_1"), INT(796), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_1"), INT(796), FLOAT(-0.0), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_1"), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniMgBasketStand', FLOAT(0.0)])
    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.24699997901916504), FLOAT(1.3319997787475586), FLOAT(-0.32899999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(-3.6440000534057617), FLOAT(212.40496826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7179994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_44")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc050
    set_current_function("Demo")
    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(160), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(796), UNDEF(0x0), INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0029999995604157448), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.9900000095367432), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0029999995604157448), UNDEF(0x0), FLOAT(1.2789998054504395), UNDEF(0x0), FLOAT(0.9900000095367432), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(8.310997009277344), UNDEF(0x0), FLOAT(33.43598937988281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6469998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), FLOAT(1.4229998588562012), UNDEF(0x0), FLOAT(1.1239995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(-1.6059999465942383), UNDEF(0x0), FLOAT(9.54800033569336), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions Demo

    CallFunction("SetDof", [INT(1)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_1"), INT(2)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_3"), INT(796), FLOAT(-0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_2"), INT(796), FLOAT(0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_3"), INT(796), INT(160), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_2"), INT(796), INT(200), INT(0), INT(0), INT(3)])
    CallFunction("chr_update", [LoadVar("PARAM_3")])
    CallFunction("chr_update", [LoadVar("PARAM_2")])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_2"), INT(1), INT(1)])
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", LoadVar("PARAM_3"))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", LoadVar("PARAM_2"))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("SwapChrid", [LoadInt(-20), LoadInt(-12)])
    CallFunction("chr_info", [LoadVar("VAR_6"), INT(0)])
    JumpWhenFalse("Loc_45", equal(LoadResult(0), INT(116)))
    Command("SetAnimation", [INT(116), INT(2), 'AniWait'])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(116), 'AniEvGyu'])
    CallFunction("end_async", [])
    CallFunction("chr_turn_to_fit_chr", [INT(116), INT(796), INT(200), INT(0), INT(0), INT(3)])
    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.0029999995604157448), FLOAT(1.5), FLOAT(0.9900000095367432), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.0029999995604157448), FLOAT(1.2789998054504395), FLOAT(0.9900000095367432), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(8.310997009277344), FLOAT(33.43598937988281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6469998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    JUMP('Loc_46')

    Label("Loc_45")

    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(0.01499999687075615), FLOAT(1.4229998588562012), FLOAT(1.1239995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(-1.6059999465942383), FLOAT(9.54800033569336), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.799999713897705), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])

    Label("Loc_46")

    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [LoadVar("VAR_5"), FLOAT(0.2999999523162842), FLOAT(0.09999999403953552)])
    CallFunction("chr_set_look_ik_influence", [LoadVar("VAR_6"), FLOAT(0.2999999523162842), FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [LoadVar("VAR_5"), LoadVar("VAR_6"), FLOAT(0.19999998807907104)])
    CallFunction("PlayVoiceStartCall", [LoadVar("VAR_5"), LoadVar("VAR_6")])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [LoadVar("VAR_6"), LoadVar("VAR_5"), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_wait_voice", [LoadVar("VAR_5"), INT(0)])
    CallFunction("PlayVoiceStartRespons", [LoadVar("VAR_6")])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_wait_voice", [LoadVar("VAR_6"), INT(0)])
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_look_ik_influence", [LoadVar("VAR_5"), INT(-1), FLOAT(0.0)])
    CallFunction("chr_set_look_ik_influence", [LoadVar("VAR_6"), INT(-1), FLOAT(0.0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_5"), FLOAT(0.0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_6"), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_info", [LoadVar("VAR_6"), INT(0)])
    JumpWhenFalse("Loc_47", equal(LoadResult(0), INT(116)))
    CallFunction("chr_release_animeclip_by_anifunc", [INT(116), 'AniEvGyu'])
    Command("SetAnimation", [INT(116), INT(2), 'AniWait'])

    Label("Loc_47")

    CallFunction("SetDof", [INT(0)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc854
    set_current_function("OnStartDemo")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions OnStartDemo

    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc8bc
    set_current_function("OnPrePlay")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions OnPrePlay

    JumpWhenFalse("Loc_48", LoadVar("PARAM_1"))
    CallFunction("OnTutorial", [INT(1)])
    JUMP('Loc_49')

    Label("Loc_48")

    CallFunction("OnTutorial", [INT(0)])

    Label("Loc_49")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc90c
    set_current_function("OnPartnerPosition")
    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(190.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

#Instructions OnPartnerPosition

    CallFunction("SetChrPos", [LoadVar("PARAM_1"), INT(796), FLOAT(0.75), FLOAT(0.0), FLOAT(3.5), FLOAT(190.0)])
    CallFunction("SetChrPos", [LoadVar("PARAM_0"), INT(796), FLOAT(-0.6999998092651367), FLOAT(0.0), FLOAT(3.5), FLOAT(170.0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc984
    set_current_function("OnPlay")
#Instructions OnPlay

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc992
    set_current_function("OnResult")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(791), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(1024), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(43111), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAtamaitai', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(43111), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions OnResult

    AssignVar("VAR_4", INT(0))
    STORE32(8)
    CallFunction("chr_set_flag", [INT(791), INT(2)])
    CallFunction("chr_is_exist", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_50", LoadResult(0))
    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), FLOAT(0.0)])

    Label("Loc_50")

    CallFunction("chr_is_exist", [LoadVar("PARAM_0")])
    JumpWhenFalse("Loc_51", LoadResult(0))
    CallFunction("chr_look_reset", [LoadVar("PARAM_0"), FLOAT(0.0)])

    Label("Loc_51")

    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("wait", [INT(0)])
    JumpWhenFalse("Loc_52", equal(LoadVar("PARAM_3"), INT(2)))
    AssignVar("VAR_8", LoadVar("PARAM_1"))
    SetVarToAnotherVarValue("VAR_6", input="VAR_8")
    AssignVar("VAR_8", LoadVar("PARAM_0"))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JUMP('Loc_53')

    Label("Loc_52")

    AssignVar("VAR_8", LoadVar("PARAM_1"))
    SetVarToAnotherVarValue("VAR_4", input="VAR_8")
    AssignVar("VAR_8", LoadVar("PARAM_0"))
    SetVarToAnotherVarValue("VAR_5", input="VAR_8")

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("PARAM_3"), INT(1)))
    CallFunction("game_update_achieve", [INT(138)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvGyu'])
    CallFunction("PlayVoiceSuccsess", [LoadVar("VAR_4")])
    CallFunction("wait", [INT(1)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniWait', FLOAT(0.0)])
    JUMP('Loc_55')

    Label("Loc_54")

    JumpWhenFalse("Loc_56", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("effect_play", [INT(65535), INT(1024), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), INT(0), FLOAT(-0.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(43111), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SetDof", [INT(1)])
    JumpWhenFalse("Loc_57", LoadVar("PARAM_2"))
    CallFunction("LoseAnime2on2", [LoadVar("VAR_6"), LoadVar("VAR_7")])
    JUMP('Loc_58')

    Label("Loc_57")

    CallFunction("LoseAnime1on1", [LoadVar("VAR_6")])

    Label("Loc_58")

    CallFunction("SetDof", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(-2), INT(0), FLOAT(0.0)])
    JUMP('Loc_55')

    Label("Loc_56")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvAtamaitai'])
    CallFunction("sound_play_se", [INT(43111), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("PlayVoiceMiss", [LoadVar("VAR_4")])
    CallFunction("wait", [INT(1)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniWait', FLOAT(0.0)])

    Label("Loc_55")

    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xce18
    set_current_function("OnManual")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'How to Play', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Victory Conditions', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'About Offense', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'About Defense', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(700), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The goal of offense is to shoot the ball into the hoop,', UNDEF(0x0), INT(10), UNDEF(0x0), 'while the goal of defense is to block the shot. Offense', UNDEF(0x0), INT(10), UNDEF(0x0), 'and defense will switch when the <C2>time limit</C> expires.', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Both players will play a round of offense and a round', UNDEF(0x0), INT(10), UNDEF(0x0), 'of defense in a set. The first player to win <C2>two sets<C1> is', UNDEF(0x0), INT(10), UNDEF(0x0), 'the victor.', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>If a game is not won after nine sets, it will end in', UNDEF(0x0), INT(10), UNDEF(0x0), 'a draw.', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1><C2>Hold and release <C1> to shoot the ball. Release when the', UNDEF(0x0), INT(10), UNDEF(0x0), 'bar hits the green zone of the gauge to score a goal.', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Press <C0><I1010><C3><C1> to jump and block an opponent's shot.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Press <C0><I1011><C3><C1> to steal the ball and run down the clock.', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions OnManual

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_67")

    JumpWhenFalse("Loc_59", INT(1))
    CallFunction("menu_create", [INT(1), INT(0), INT(11), INT(28)])
    CallFunction("menu_additem", [INT(1), 'How to Play', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Victory Conditions', INT(1)])
    CallFunction("menu_additem", [INT(1), 'About Offense', INT(2)])
    CallFunction("menu_additem", [INT(1), 'About Defense', INT(3)])
    CallFunction("menu_set_cursor_pos", [INT(1), LoadVar("VAR_1")])
    CallFunction("menu_open", [INT(1), INT(-1), INT(700), INT(1), ''])
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_60", LoadResult(0))
    AssignVar("VAR_3", INT(100))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_60")

    CallFunction("menu_get_cursor_pos", [INT(1)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_close", [INT(1)])
    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_61", equal(LoadResult(0), INT(100)))
    JumpWhenTrue("Loc_62", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_63", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_64", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_65", equal(LoadResult(0), INT(3)))
    JUMP('Loc_66')

    Label("Loc_61")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()

    Label("Loc_62")

    Command("Cmd_text_08", [INT(65535), '<C1>The goal of offense is to shoot the ball into the hoop,', INT(10), 'while the goal of defense is to block the shot. Offense', INT(10), 'and defense will switch when the <C2>time limit</C> expires.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_63")

    Command("Cmd_text_08", [INT(65535), '<C1>Both players will play a round of offense and a round', INT(10), 'of defense in a set. The first player to win <C2>two sets<C1> is', INT(10), 'the victor.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>If a game is not won after nine sets, it will end in', INT(10), 'a draw.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_64")

    Command("Cmd_text_08", [INT(65535), '<C1><C2>Hold and release <C1> to shoot the ball. Release when the', INT(10), 'bar hits the green zone of the gauge to score a goal.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_65")

    Command("Cmd_text_08", [INT(65535), "<C1>Press <C0><I1010><C3><C1> to jump and block an opponent's shot.", INT(10), 'Press <C0><I1011><C3><C1> to steal the ball and run down the clock.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_66')

    Label("Loc_66")

    POP(4)
    JUMP('Loc_67')

    Label("Loc_59")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xd196
    set_current_function("OnTutorial")
#Instructions OnTutorial

    JumpWhenFalse("Loc_68", equal(LoadVar("PARAM_0"), INT(1)))

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("PARAM_0"), INT(0)))

    Label("Loc_69")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd1cc
    set_current_function("GetChrJumpHeight")
#Instructions GetChrJumpHeight

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_70", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_70", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_70", equal(LoadResult(0), INT(19)))
    JUMP('Loc_71')

    Label("Loc_70")

    AssignVar("VAR_1", FLOAT(0.3999999761581421))
    SAVERESULT(0)
    Return()

    Label("Loc_71")

    AssignVar("VAR_1", FLOAT(0.09999999403953552))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd221
    set_current_function("YesNoMenu")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Return to menu?', UNDEF(0x0), INT(10), UNDEF(0x0), '(Doing this will forfeit the current match.)', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Yes', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'No', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions YesNoMenu

    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Return to menu?', INT(10), '(Doing this will forfeit the current match.)', INT(16), INT(22)])
    CallFunction("menu_create", [INT(1), INT(0), INT(11), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Yes', INT(0)])
    CallFunction("menu_additem", [INT(1), 'No', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_72", LoadResult(0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_72")

    CallFunction("menu_close", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_reset_coordinate", [])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xd3ce
    set_current_function("PadVibrate")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

#Instructions PadVibrate

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_73", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_74", equal(LoadResult(0), INT(2)))
    JUMP('Loc_75')

    Label("Loc_73")

    CallFunction("pad_vibrate", [FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.0)])
    JUMP('Loc_75')

    Label("Loc_74")

    CallFunction("pad_vibrate", [FLOAT(0.0), FLOAT(0.6999998092651367), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.0)])
    JUMP('Loc_75')

    Label("Loc_75")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd471
    set_current_function("SwapChrid")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions SwapChrid

    CallFunction("chr_info", [LoadVar2("PARAM_0"), INT(0)])
    JumpWhenFalse("Loc_76", equal(LoadResult(0), INT(0)))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", LoadVar2("PARAM_1"))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", LoadVar2("PARAM_0"))
    WriteAtIndex("VAR_3", index="PARAM_1")
    AssignVar("VAR_3", LoadVar("VAR_2"))
    WriteAtIndex("VAR_3", index="PARAM_0")
    POP(4)

    Label("Loc_76")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd4d9
    set_current_function("SetChrPos")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions SetChrPos

    CallFunction("chr_is_exist", [LoadVar("PARAM_5")])
    JumpWhenFalse("Loc_77", LoadResult(0))
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(0), INT(0), or1(INT(65536), INT(64))])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_update", [LoadVar("PARAM_5")])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_5"), INT(10), INT(1)])

    Label("Loc_77")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd5b6
    set_current_function("SetChrFlag")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SetChrFlag

    CallFunction("chr_is_exist", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_78", LoadResult(0))
    CallFunction("chr_set_flag", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_78")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd5fe
    set_current_function("ResetChrFlag")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ResetChrFlag

    CallFunction("chr_is_exist", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_79", LoadResult(0))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_79")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd646
    set_current_function("SetDof")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions SetDof

    JumpWhenFalse("Loc_80", LoadVar("PARAM_0"))
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(3.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(0.0), FLOAT(10.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    JUMP('Loc_81')

    Label("Loc_80")

    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])

    Label("Loc_81")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd74a
    set_current_function("Draw")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.03700000047683716), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(-5.494998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(-8.963996887207031), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(-8.963996887207031), UNDEF(0x0), FLOAT(190.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.675999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Draw

    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.03700000047683716), FLOAT(3.0), FLOAT(-5.494998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(-8.963996887207031), FLOAT(170.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(-8.963996887207031), FLOAT(190.0), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.675999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd900
    set_current_function("WinAnime2on2")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0599999874830246), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(4.243000030517578), UNDEF(0x0), FLOAT(0.4249999523162842), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5689997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions WinAnime2on2

    CallFunction("chr_reset_flag", [LoadVar("PARAM_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_1"), INT(796), subtract(INT(180), INT(20)), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_0"), INT(796), add(INT(180), INT(20)), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_1"), INT(796), FLOAT(-0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_0"), INT(796), FLOAT(0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_1"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_0"), INT(1), INT(1)])
    CallFunction("PlayVoiceWin", [INT(0), INT(1), LoadVar("PARAM_1"), INT(65535)])
    CallFunction("PlayVoiceWin", [INT(0), INT(1), LoadVar("PARAM_0"), INT(65535)])
    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.0599999874830246), FLOAT(1.3319997787475586), FLOAT(0.37099993228912354), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(4.243000030517578), FLOAT(0.4249999523162842), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5689997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("SwapChrid", [LoadInt(-16), LoadInt(-16)])
    CallFunction("chr_look_camera", [LoadVar("PARAM_1"), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("chr_look_camera", [LoadVar("PARAM_0"), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PlayGalleryApplause", [])
    CallFunction("PlayVoiceWin", [INT(1), INT(1), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_wait_voice", [LoadVar("PARAM_1"), INT(0)])
    CallFunction("PlayVoiceWin", [INT(1), INT(1), LoadVar("PARAM_0"), LoadVar("PARAM_1")])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_wait_voice", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PlayVoiceWin", [INT(2), INT(1), LoadVar("PARAM_1"), INT(65535)])
    CallFunction("PlayVoiceWin", [INT(2), INT(1), LoadVar("PARAM_0"), INT(65535)])
    CallFunction("StopGalleryApplause", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xddfe
    set_current_function("WinAnime1on1")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-6.338998794555664), UNDEF(0x0), FLOAT(189.0009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions WinAnime1on1

    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_0"), INT(796), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_0"), INT(796), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_0"), INT(1), INT(1)])
    CallFunction("chr_update", [LoadVar("PARAM_0")])
    CallFunction("chr_look_camera", [LoadVar("PARAM_0"), FLOAT(0.09999999403953552), INT(-1)])
    CallFunction("PlayVoiceWin", [INT(0), INT(0), LoadVar("PARAM_0"), INT(65535)])
    CallFunction("camera_lookat_chr2", [LoadVar("PARAM_0"), 'Head', FLOAT(0.0), FLOAT(-0.09999999403953552), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_0"), FLOAT(-6.338998794555664), FLOAT(189.0009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PlayVoiceWin", [INT(1), INT(0), LoadVar("PARAM_0"), INT(65535)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_wait_voice", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PlayVoiceWin", [INT(2), INT(0), LoadVar("PARAM_0"), INT(65535)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe133
    set_current_function("LoseAnime2on2")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0599999874830246), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5689997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'PlayVoiceLose', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'PlayVoiceLose', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0599999874830246), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(796), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5689997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'PlayVoiceLose', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'PlayVoiceLose', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions LoseAnime2on2

    CallFunction("chr_reset_flag", [LoadVar("PARAM_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_1"), INT(796), subtract(INT(180), INT(20)), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_0"), INT(796), add(INT(180), INT(20)), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_1"), INT(796), FLOAT(-0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_0"), INT(796), FLOAT(0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_1"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_0"), INT(1), INT(1)])
    CallFunction("PlayVoiceLose", [INT(0), INT(1), LoadVar("PARAM_1")])
    CallFunction("PlayVoiceLose", [INT(0), INT(1), LoadVar("PARAM_0")])
    CallFunction("camera_lookat_chr2", [INT(796), '', FLOAT(-0.0599999874830246), FLOAT(1.3319997787475586), FLOAT(0.37099993228912354), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(796), FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5689997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(0), INT(3), INT(-1)])
    CallFunction("SwapChrid", [LoadInt(-16), LoadInt(-16)])
    Command("Cmd_system_03", [LoadVar("PARAM_1"), INT(0), 'PlayVoiceLose', INT(1), INT(1), LoadVar("PARAM_1")])
    Command("Cmd_system_03", [LoadVar("PARAM_0"), INT(0), 'PlayVoiceLose', INT(1), INT(1), LoadVar("PARAM_0")])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("terminate", [LoadVar("PARAM_1"), INT(0)])
    CallFunction("terminate", [LoadVar("PARAM_0"), INT(0)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("PlayVoiceLose", [INT(2), INT(1), LoadVar("PARAM_1")])
    CallFunction("PlayVoiceLose", [INT(2), INT(1), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe5e3
    set_current_function("LoseAnime1on1")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(796), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions LoseAnime1on1

    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_0"), INT(796), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_0"), INT(796), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_0"), INT(1), INT(1)])
    CallFunction("chr_update", [LoadVar("PARAM_0")])
    CallFunction("PlayVoiceLose", [INT(0), INT(0), LoadVar("PARAM_0")])
    CallFunction("camera_lookat_chr2", [LoadVar("PARAM_0"), '', FLOAT(0.0), FLOAT(1.3999996185302734), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_0"), FLOAT(0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PlayVoiceLose", [INT(1), INT(0), LoadVar("PARAM_0")])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("PlayVoiceLose", [INT(2), INT(0), LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe8e6
    set_current_function("PlayVoiceSuccsess")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20040), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20117), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20187), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20247), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20427), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20487), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20547), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21095), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21145), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20687), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20617), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20746), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21025), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21195), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21295), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21255), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21335), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20040), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20117), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20187), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20247), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20427), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20487), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20547), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21095), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21145), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20687), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20617), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20746), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21025), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21195), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21295), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21255), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21335), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21375), UNDEF(0x0)],
    )

#Instructions PlayVoiceSuccsess

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_82", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_83", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_84", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_85", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_86", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_87", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_88", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_89", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_90", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_91", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_92", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_93", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_94", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_95", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_96", equal(LoadResult(0), INT(159)))
    JumpWhenTrue("Loc_97", equal(LoadResult(0), INT(23)))
    JumpWhenTrue("Loc_98", equal(LoadResult(0), INT(24)))
    JumpWhenTrue("Loc_99", equal(LoadResult(0), INT(62)))
    JumpWhenTrue("Loc_100", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_101", equal(LoadResult(0), INT(151)))
    JumpWhenTrue("Loc_102", equal(LoadResult(0), INT(152)))
    JUMP('Loc_103')

    Label("Loc_82")

    Command("Cmd_sound_22", [INT(65534), INT(20040)])
    JUMP('Loc_103')

    Label("Loc_83")

    Command("Cmd_sound_22", [INT(65534), INT(20117)])
    JUMP('Loc_103')

    Label("Loc_84")

    Command("Cmd_sound_22", [INT(65534), INT(20187)])
    JUMP('Loc_103')

    Label("Loc_85")

    Command("Cmd_sound_22", [INT(65534), INT(20247)])
    JUMP('Loc_103')

    Label("Loc_86")

    Command("Cmd_sound_22", [INT(65534), INT(20307)])
    JUMP('Loc_103')

    Label("Loc_87")

    Command("Cmd_sound_22", [INT(65534), INT(20367)])
    JUMP('Loc_103')

    Label("Loc_88")

    Command("Cmd_sound_22", [INT(65534), INT(20427)])
    JUMP('Loc_103')

    Label("Loc_89")

    Command("Cmd_sound_22", [INT(65534), INT(20487)])
    JUMP('Loc_103')

    Label("Loc_90")

    Command("Cmd_sound_22", [INT(65534), INT(20547)])
    JUMP('Loc_103')

    Label("Loc_91")

    JUMP('Loc_103')

    Label("Loc_92")

    Command("Cmd_sound_22", [INT(65534), INT(21095)])
    JUMP('Loc_103')

    Label("Loc_93")

    Command("Cmd_sound_22", [INT(65534), INT(21145)])
    JUMP('Loc_103')

    Label("Loc_94")

    Command("Cmd_sound_22", [INT(65534), INT(20687)])
    JUMP('Loc_103')

    Label("Loc_95")

    Command("Cmd_sound_22", [INT(65534), INT(20617)])
    JUMP('Loc_103')

    Label("Loc_96")

    Command("Cmd_sound_22", [INT(65534), INT(20746)])
    JUMP('Loc_103')

    Label("Loc_97")

    Command("Cmd_sound_22", [INT(65534), INT(21025)])
    JUMP('Loc_103')

    Label("Loc_98")

    Command("Cmd_sound_22", [INT(65534), INT(21195)])
    JUMP('Loc_103')

    Label("Loc_99")

    Command("Cmd_sound_22", [INT(65534), INT(21295)])
    JUMP('Loc_103')

    Label("Loc_100")

    Command("Cmd_sound_22", [INT(65534), INT(21255)])
    JUMP('Loc_103')

    Label("Loc_101")

    Command("Cmd_sound_22", [INT(65534), INT(21335)])
    JUMP('Loc_103')

    Label("Loc_102")

    Command("Cmd_sound_22", [INT(65534), INT(21375)])
    JUMP('Loc_103')

    Label("Loc_103")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xec36
    set_current_function("PlayVoiceMiss")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20041), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20118), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20188), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20248), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20308), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20368), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20428), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20488), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20548), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21096), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21146), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20688), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20618), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20747), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21026), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21196), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21296), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21336), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21376), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20041), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20118), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20188), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20248), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20308), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20368), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20428), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20488), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20548), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21096), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21146), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20688), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20618), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(20747), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21026), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21196), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21296), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21336), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(21376), UNDEF(0x0)],
    )

#Instructions PlayVoiceMiss

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_104", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_105", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_106", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_107", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_108", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_109", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_110", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_111", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_112", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_113", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_114", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_115", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_116", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_117", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_118", equal(LoadResult(0), INT(159)))
    JumpWhenTrue("Loc_119", equal(LoadResult(0), INT(23)))
    JumpWhenTrue("Loc_120", equal(LoadResult(0), INT(24)))
    JumpWhenTrue("Loc_121", equal(LoadResult(0), INT(62)))
    JumpWhenTrue("Loc_122", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_123", equal(LoadResult(0), INT(151)))
    JumpWhenTrue("Loc_124", equal(LoadResult(0), INT(152)))
    JUMP('Loc_125')

    Label("Loc_104")

    Command("Cmd_sound_22", [INT(65534), INT(20041)])
    JUMP('Loc_125')

    Label("Loc_105")

    Command("Cmd_sound_22", [INT(65534), INT(20118)])
    JUMP('Loc_125')

    Label("Loc_106")

    Command("Cmd_sound_22", [INT(65534), INT(20188)])
    JUMP('Loc_125')

    Label("Loc_107")

    Command("Cmd_sound_22", [INT(65534), INT(20248)])
    JUMP('Loc_125')

    Label("Loc_108")

    Command("Cmd_sound_22", [INT(65534), INT(20308)])
    JUMP('Loc_125')

    Label("Loc_109")

    Command("Cmd_sound_22", [INT(65534), INT(20368)])
    JUMP('Loc_125')

    Label("Loc_110")

    Command("Cmd_sound_22", [INT(65534), INT(20428)])
    JUMP('Loc_125')

    Label("Loc_111")

    Command("Cmd_sound_22", [INT(65534), INT(20488)])
    JUMP('Loc_125')

    Label("Loc_112")

    Command("Cmd_sound_22", [INT(65534), INT(20548)])
    JUMP('Loc_125')

    Label("Loc_113")

    JUMP('Loc_125')

    Label("Loc_114")

    Command("Cmd_sound_22", [INT(65534), INT(21096)])
    JUMP('Loc_125')

    Label("Loc_115")

    Command("Cmd_sound_22", [INT(65534), INT(21146)])
    JUMP('Loc_125')

    Label("Loc_116")

    Command("Cmd_sound_22", [INT(65534), INT(20688)])
    JUMP('Loc_125')

    Label("Loc_117")

    Command("Cmd_sound_22", [INT(65534), INT(20618)])
    JUMP('Loc_125')

    Label("Loc_118")

    Command("Cmd_sound_22", [INT(65534), INT(20747)])
    JUMP('Loc_125')

    Label("Loc_119")

    Command("Cmd_sound_22", [INT(65534), INT(21026)])
    JUMP('Loc_125')

    Label("Loc_120")

    Command("Cmd_sound_22", [INT(65534), INT(21196)])
    JUMP('Loc_125')

    Label("Loc_121")

    Command("Cmd_sound_22", [INT(65534), INT(21296)])
    JUMP('Loc_125')

    Label("Loc_122")

    Command("Cmd_sound_22", [INT(65534), INT(21256)])
    JUMP('Loc_125')

    Label("Loc_123")

    Command("Cmd_sound_22", [INT(65534), INT(21336)])
    JUMP('Loc_125')

    Label("Loc_124")

    Command("Cmd_sound_22", [INT(65534), INT(21376)])
    JUMP('Loc_125')

    Label("Loc_125")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xef86
    set_current_function("PlayVoiceWin")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[222223333333333332]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[2222233333332]#G[2]#g[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11111222]#G[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[111111111112]#G[2]#g[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAsenugui', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAsenugui', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1]#G[0]#g[0]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAsenugui', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[2]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMegane', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMeganeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMegane', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMeganeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMegane', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMeganeEnd', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteAtama', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteAtama', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRyoteAtama', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[000033333333332]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[222223]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[1]#g[1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHakushu2', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHakushu2', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[1]#g[1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHakushu2', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[222223333333333332]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[2222233333332]#G[2]#g[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11111222]#G[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[111111111112]#G[2]#g[2]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAsenugui', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAsenugui', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1]#G[0]#g[0]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAsenugui', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[2]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMegane', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMeganeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMegane', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMeganeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMegane', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMeganeEnd', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteAtama', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteAtama', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRyoteAtama', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[000033333333332]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[222223]#G[2]#g[2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[1]#g[1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHakushu2', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHakushu2', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[11112]#G[1]#g[1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHakushu2', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayVoiceWin

    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", LoadVar("PARAM_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_126", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_127", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_128", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_129", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_130", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_131", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_132", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_133", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_134", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_135", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_136", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_137", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_138", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_139", equal(LoadResult(0), INT(116)))
    JUMP('Loc_140')

    Label("Loc_126")

    JumpWhenFalse("Loc_141", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_141")

    JumpWhenFalse("Loc_142", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_142")

    JumpWhenFalse("Loc_143", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_144", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_145')

    Label("Loc_144")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_145")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTekosiRyote', FLOAT(0.5)])

    Label("Loc_143")

    JUMP('Loc_146')

    Label("Loc_127")

    JumpWhenFalse("Loc_147", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTemune'])

    Label("Loc_147")

    JumpWhenFalse("Loc_148", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTemune'])

    Label("Loc_148")

    JumpWhenFalse("Loc_149", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_150", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_151')

    Label("Loc_150")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_151")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[222223333333333332]'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTemune', FLOAT(0.5)])

    Label("Loc_149")

    JUMP('Loc_146')

    Label("Loc_128")

    JumpWhenFalse("Loc_152", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvGyuRyote'])

    Label("Loc_152")

    JumpWhenFalse("Loc_153", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvGyuRyote'])

    Label("Loc_153")

    JumpWhenFalse("Loc_154", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_155", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_156')

    Label("Loc_155")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_156")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[2222233333332]#G[2]#g[2]'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(3), 'AniEvGyuRyote', FLOAT(0.5)])

    Label("Loc_154")

    JUMP('Loc_146')

    Label("Loc_129")

    JumpWhenFalse("Loc_157", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosi'])

    Label("Loc_157")

    JumpWhenFalse("Loc_158", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosi'])

    Label("Loc_158")

    JumpWhenFalse("Loc_159", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_160", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_161')

    Label("Loc_160")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_161")

    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11111222]#G[2]'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTekosi', FLOAT(0.5)])

    Label("Loc_159")

    JUMP('Loc_146')

    Label("Loc_130")

    JumpWhenFalse("Loc_162", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTemune'])

    Label("Loc_162")

    JumpWhenFalse("Loc_163", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTemune'])

    Label("Loc_163")

    JumpWhenFalse("Loc_164", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_165", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_166')

    Label("Loc_165")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_166")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[111111111112]#G[2]#g[2]'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTemune', FLOAT(0.5)])

    Label("Loc_164")

    JUMP('Loc_146')

    Label("Loc_131")

    JumpWhenFalse("Loc_167", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvAsenugui'])

    Label("Loc_167")

    JumpWhenFalse("Loc_168", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvAsenugui'])

    Label("Loc_168")

    JumpWhenFalse("Loc_169", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_170", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_171')

    Label("Loc_170")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_171")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[1]#G[0]#g[0]'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvAsenugui', FLOAT(0.5), FLOAT(1.0), INT(64)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[2]#G[2]#g[2]#M_4'])

    Label("Loc_169")

    JUMP('Loc_146')

    Label("Loc_132")

    JumpWhenFalse("Loc_172", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_172")

    JumpWhenFalse("Loc_173", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_173")

    JumpWhenFalse("Loc_174", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_175", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_176')

    Label("Loc_175")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_176")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTekosiRyote', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_174")

    JUMP('Loc_146')

    Label("Loc_133")

    JumpWhenFalse("Loc_177", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvUdegumiF'])

    Label("Loc_177")

    JumpWhenFalse("Loc_178", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvUdegumiF'])

    Label("Loc_178")

    JumpWhenFalse("Loc_179", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_180", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_181')

    Label("Loc_180")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_181")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvUdegumiF', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_179")

    JUMP('Loc_146')

    Label("Loc_134")

    JumpWhenFalse("Loc_182", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvMegane'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvMeganeEnd'])

    Label("Loc_182")

    JumpWhenFalse("Loc_183", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvMegane'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvMeganeEnd'])

    Label("Loc_183")

    JumpWhenFalse("Loc_184", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_185", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_186')

    Label("Loc_185")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_186")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvMegane', FLOAT(0.5), FLOAT(1.0), INT(64)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvMeganeEnd', FLOAT(0.19999998807907104)])

    Label("Loc_184")

    JUMP('Loc_146')

    Label("Loc_135")

    JumpWhenFalse("Loc_187", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvRyoteAtama'])

    Label("Loc_187")

    JumpWhenFalse("Loc_188", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvRyoteAtama'])

    Label("Loc_188")

    JumpWhenFalse("Loc_189", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_190", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_191')

    Label("Loc_190")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_191")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvRyoteAtama', FLOAT(0.5), FLOAT(1.0)])

    Label("Loc_189")

    JUMP('Loc_146')

    Label("Loc_136")

    JumpWhenFalse("Loc_192", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_192")

    JumpWhenFalse("Loc_193", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_193")

    JumpWhenFalse("Loc_194", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_195", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_196')

    Label("Loc_195")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_196")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[000033333333332]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTekosiRyote', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_194")

    JUMP('Loc_146')

    Label("Loc_137")

    JumpWhenFalse("Loc_197", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvSian'])

    Label("Loc_197")

    JumpWhenFalse("Loc_198", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvSian'])

    Label("Loc_198")

    JumpWhenFalse("Loc_199", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_200", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_201')

    Label("Loc_200")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_201")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[222223]#G[2]#g[2]#M_4'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvSian', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_199")

    JUMP('Loc_146')

    Label("Loc_138")

    JumpWhenFalse("Loc_202", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvGyu'])

    Label("Loc_202")

    JumpWhenFalse("Loc_203", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvGyu'])

    Label("Loc_203")

    JumpWhenFalse("Loc_204", equal(LoadVar("PARAM_3"), INT(1)))
    JumpWhenFalse("Loc_205", LoadVar("PARAM_2"))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_206')

    Label("Loc_205")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_206")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[1]#g[1]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvGyu', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_204")

    JUMP('Loc_146')

    Label("Loc_139")

    JumpWhenFalse("Loc_207", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvHakushu2'])

    Label("Loc_207")

    JumpWhenFalse("Loc_208", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvHakushu2'])

    Label("Loc_208")

    JumpWhenFalse("Loc_209", equal(LoadVar("PARAM_3"), INT(1)))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("chr_look_chr", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(0.5)])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L[11112]#G[1]#g[1]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvHakushu2', FLOAT(0.5), FLOAT(1.0), INT(64)])

    Label("Loc_209")

    JUMP('Loc_146')

    Label("Loc_140")

    JumpWhenFalse("Loc_210", equal(LoadVar("PARAM_3"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_210")

    JumpWhenFalse("Loc_211", equal(LoadVar("PARAM_3"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_1"), 'AniEvTekosiRyote'])

    Label("Loc_211")

    JumpWhenFalse("Loc_212", equal(LoadVar("PARAM_3"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'DefaultFace'])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniEvTekosiRyote', FLOAT(0.5)])

    Label("Loc_212")

    JUMP('Loc_146')

    Label("Loc_146")

    JumpWhenFalse("Loc_213", LoadVar("VAR_4"))
    Command("Cmd_sound_22", [LoadVar("PARAM_1"), LoadVar("VAR_4")])

    Label("Loc_213")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x100af
    set_current_function("PlayVoiceLose")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamaitai', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamaitai', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAtamaitai', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#gG[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[4]#G[4]#M_F', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHirumi', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMukkii', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMukkii', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[01]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMukkii', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSekibarai', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSekibarai', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSekibarai', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[001]#l[001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAtamakaki', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[001]#l[001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamaitai', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamaitai', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAtamaitai', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#gG[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[4]#G[4]#M_F', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvHirumi', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMukkii', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvMukkii', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[01]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvMukkii', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSekibarai', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvSekibarai', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0000001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvSekibarai', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[001]#l[001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvAtamakaki', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[001]#l[001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0001]#G[4]#g[4]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00001]#G[00004]#g[00004]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayVoiceLose

    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_214", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_215", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_216", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_217", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_218", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_219", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_220", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_221", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_222", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_223", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_224", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_225", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_226", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_227", equal(LoadResult(0), INT(116)))
    JUMP('Loc_228')

    Label("Loc_214")

    JumpWhenFalse("Loc_229", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvAtamaitai'])

    Label("Loc_229")

    JumpWhenFalse("Loc_230", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvAtamaitai'])

    Label("Loc_230")

    JumpWhenFalse("Loc_231", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00001]#G[00004]#g[00004]'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvAtamaitai', FLOAT(0.5)])

    Label("Loc_231")

    JUMP('Loc_232')

    Label("Loc_215")

    JumpWhenFalse("Loc_233", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvHuan'])

    Label("Loc_233")

    JumpWhenFalse("Loc_234", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvHuan'])

    Label("Loc_234")

    JumpWhenFalse("Loc_235", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00001]#G[00004]#g[00004]'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvHuan', FLOAT(0.5)])

    Label("Loc_235")

    JUMP('Loc_232')

    Label("Loc_216")

    JumpWhenFalse("Loc_236", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_236")

    JumpWhenFalse("Loc_237", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_237")

    JumpWhenFalse("Loc_238", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00001]#G[00004]#gG[00004]'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvGakkari', FLOAT(0.5)])

    Label("Loc_238")

    JUMP('Loc_232')

    Label("Loc_217")

    JumpWhenFalse("Loc_239", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvHirumi'])

    Label("Loc_239")

    JumpWhenFalse("Loc_240", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvHirumi'])

    Label("Loc_240")

    JumpWhenFalse("Loc_241", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[4]#G[4]#M_F'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvHirumi', FLOAT(0.5)])

    Label("Loc_241")

    JUMP('Loc_232')

    Label("Loc_218")

    JumpWhenFalse("Loc_242", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvRyoteMae'])

    Label("Loc_242")

    JumpWhenFalse("Loc_243", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvRyoteMae'])

    Label("Loc_243")

    JumpWhenFalse("Loc_244", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0000001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvRyoteMae', FLOAT(0.5)])

    Label("Loc_244")

    JUMP('Loc_232')

    Label("Loc_219")

    JumpWhenFalse("Loc_245", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSian'])

    Label("Loc_245")

    JumpWhenFalse("Loc_246", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSian'])

    Label("Loc_246")

    JumpWhenFalse("Loc_247", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0000001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvSian', FLOAT(0.5)])

    Label("Loc_247")

    JUMP('Loc_232')

    Label("Loc_220")

    JumpWhenFalse("Loc_248", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvMukkii'])

    Label("Loc_248")

    JumpWhenFalse("Loc_249", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvMukkii'])

    Label("Loc_249")

    JumpWhenFalse("Loc_250", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[01]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvMukkii', FLOAT(0.5)])

    Label("Loc_250")

    JUMP('Loc_232')

    Label("Loc_221")

    JumpWhenFalse("Loc_251", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSian'])

    Label("Loc_251")

    JumpWhenFalse("Loc_252", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSian'])

    Label("Loc_252")

    JumpWhenFalse("Loc_253", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0000001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvSian', FLOAT(0.5)])

    Label("Loc_253")

    JUMP('Loc_232')

    Label("Loc_222")

    JumpWhenFalse("Loc_254", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSekibarai'])

    Label("Loc_254")

    JumpWhenFalse("Loc_255", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvSekibarai'])

    Label("Loc_255")

    JumpWhenFalse("Loc_256", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0000001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvSekibarai', FLOAT(0.5)])

    Label("Loc_256")

    JUMP('Loc_232')

    Label("Loc_223")

    JumpWhenFalse("Loc_257", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvAtamakaki'])

    Label("Loc_257")

    JumpWhenFalse("Loc_258", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvAtamakaki'])

    Label("Loc_258")

    JumpWhenFalse("Loc_259", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[001]#l[001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvAtamakaki', FLOAT(0.5)])

    Label("Loc_259")

    JUMP('Loc_232')

    Label("Loc_224")

    JumpWhenFalse("Loc_260", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_260")

    JumpWhenFalse("Loc_261", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_261")

    JumpWhenFalse("Loc_262", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[001]#l[001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvGakkari', FLOAT(0.5)])

    Label("Loc_262")

    JUMP('Loc_232')

    Label("Loc_225")

    JumpWhenFalse("Loc_263", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvUdegumiF'])

    Label("Loc_263")

    JumpWhenFalse("Loc_264", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvUdegumiF'])

    Label("Loc_264")

    JumpWhenFalse("Loc_265", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvUdegumiF', FLOAT(0.5)])
    CallFunction("chr_look_dir", [LoadVar("PARAM_0"), INT(0), INT(-30), FLOAT(0.5)])

    Label("Loc_265")

    JUMP('Loc_232')

    Label("Loc_226")

    JumpWhenFalse("Loc_266", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_266")

    JumpWhenFalse("Loc_267", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_267")

    JumpWhenFalse("Loc_268", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0001]#G[4]#g[4]#M_0'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvGakkari', FLOAT(0.5)])

    Label("Loc_268")

    JUMP('Loc_232')

    Label("Loc_227")

    JumpWhenFalse("Loc_269", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_269")

    JumpWhenFalse("Loc_270", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_270")

    JumpWhenFalse("Loc_271", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00001]#G[00004]#g[00004]'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvGakkari', FLOAT(0.5)])

    Label("Loc_271")

    JUMP('Loc_232')

    Label("Loc_228")

    JumpWhenFalse("Loc_272", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_272")

    JumpWhenFalse("Loc_273", equal(LoadVar("PARAM_2"), INT(2)))
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("PARAM_0"), 'AniEvGakkari'])

    Label("Loc_273")

    JumpWhenFalse("Loc_274", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'DefaultFace'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00001]#G[00004]#g[00004]'])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvGakkari', FLOAT(0.5)])

    Label("Loc_274")

    JUMP('Loc_232')

    Label("Loc_232")

    JumpWhenFalse("Loc_275", LoadVar("VAR_3"))
    Command("Cmd_sound_22", [LoadVar("PARAM_0"), LoadVar("VAR_3")])

    Label("Loc_275")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10ec2
    set_current_function("PlayVoiceStartCall")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_2#g_2#M_4#E_0#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4#E_0#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_2#g_2#M_4#E_0#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4#E_0#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayVoiceStartCall

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("SwapChrid", [LoadInt(-20), LoadInt(-20)])
    AssignVar("VAR_3", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(116)))
    JUMP('Loc_277')

    Label("Loc_276")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L_0#l_0#G_2#g_2#M_4#E_0#B_0#S[0]#P[0]#H[0]'])
    JUMP('Loc_278')

    Label("Loc_277")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_face", [LoadVar("PARAM_1"), '#L_0#l_0#G_1#g_1#M_4#E_0#B_0#S[0]#P[0]#H[0]'])
    JUMP('Loc_278')

    Label("Loc_278")

    JumpWhenFalse("Loc_279", LoadVar("VAR_2"))
    Command("Cmd_sound_22", [LoadVar("PARAM_1"), LoadVar("VAR_2")])

    Label("Loc_279")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1100d
    set_current_function("PlayVoiceStartRespons")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[003333330]#l[003333330]#G_0#g_0#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[010]#l[010]#G_3#g_3#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[010]#l[010]#G[3#80w1]#g[3#80w1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#80w0]#l[1#80w0]#G[1]#g[1]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00010]#l[00010]#G[0002]#g[0002]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#80w0]#l[1#80w0]#G[4#80w2]#g[4#80w2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#60w0]#l[1#60w0]#G[1#60w1]#g[1#60w1]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[3#80w0]#l[3#80w0]#G[0#60w2]#g[0#60w2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0#30w3]#l[0#30w3]#G[2#30w0]#g[2#30w0]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[3#50w0]#l[3#50w0]#G_2#g_2#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0#40w10]#l[0#40w10]#G_3#g_3#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[003333330]#l[003333330]#G_0#g_0#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[010]#l[010]#G_3#g_3#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[010]#l[010]#G[3#80w1]#g[3#80w1]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#80w0]#l[1#80w0]#G[1]#g[1]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[00010]#l[00010]#G[0002]#g[0002]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#80w0]#l[1#80w0]#G[4#80w2]#g[4#80w2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[1#60w0]#l[1#60w0]#G[1#60w1]#g[1#60w1]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_1#g_1#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[3#80w0]#l[3#80w0]#G[0#60w2]#g[0#60w2]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0#30w3]#l[0#30w3]#G[2#30w0]#g[2#30w0]#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[3#50w0]#l[3#50w0]#G_2#g_2#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[0#40w10]#l[0#40w10]#G_3#g_3#M_4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayVoiceStartRespons

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_280", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_281", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_282", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_283", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_284", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_285", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_286", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_287", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_288", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_289", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_290", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_291", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_292", equal(LoadResult(0), INT(116)))
    JUMP('Loc_293')

    Label("Loc_280")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[003333330]#l[003333330]#G_0#g_0#M_4'])
    JUMP('Loc_293')

    Label("Loc_281")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[010]#l[010]#G_3#g_3#M_4'])
    JUMP('Loc_293')

    Label("Loc_282")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[010]#l[010]#G[3#80w1]#g[3#80w1]#M_0'])
    JUMP('Loc_293')

    Label("Loc_283")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[1#80w0]#l[1#80w0]#G[1]#g[1]#M_4'])
    JUMP('Loc_293')

    Label("Loc_284")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[00010]#l[00010]#G[0002]#g[0002]#M_4'])
    JUMP('Loc_293')

    Label("Loc_285")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L_0#l_0#G_1#g_1#M_4'])
    JUMP('Loc_293')

    Label("Loc_286")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[1#80w0]#l[1#80w0]#G[4#80w2]#g[4#80w2]#M_4'])
    JUMP('Loc_293')

    Label("Loc_287")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[1#60w0]#l[1#60w0]#G[1#60w1]#g[1#60w1]#M_4'])
    JUMP('Loc_293')

    Label("Loc_288")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L_0#l_0#G_1#g_1#M_4'])
    JUMP('Loc_293')

    Label("Loc_289")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[3#80w0]#l[3#80w0]#G[0#60w2]#g[0#60w2]#M_4'])
    JUMP('Loc_293')

    Label("Loc_290")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0#30w3]#l[0#30w3]#G[2#30w0]#g[2#30w0]#M_4'])
    JUMP('Loc_293')

    Label("Loc_291")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[3#50w0]#l[3#50w0]#G_2#g_2#M_4'])
    JUMP('Loc_293')

    Label("Loc_292")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    Command("SetAnimation", [INT(116), INT(2), 'AniEvGyu'])
    CallFunction("chr_face", [LoadVar("PARAM_0"), '#L[0#40w10]#l[0#40w10]#G_3#g_3#M_4'])
    JUMP('Loc_293')

    Label("Loc_293")

    JumpWhenFalse("Loc_294", LoadVar("VAR_1"))
    Command("Cmd_sound_22", [LoadVar("PARAM_0"), LoadVar("VAR_1")])

    Label("Loc_294")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1139f
    set_current_function("PlayVoiceStartEnemy")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayVoiceStartEnemy

    JumpWhenFalse("Loc_295", Load32(8))
    AssignVar("VAR_1", INT(0))
    SAVERESULT(0)
    Return()

    Label("Loc_295")

    AssignVar("VAR_1", INT(1))
    STORE32(8)
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_296", equal(LoadResult(0), INT(11251)))
    JumpWhenTrue("Loc_296", equal(LoadResult(0), INT(11913)))
    JumpWhenTrue("Loc_296", equal(LoadResult(0), INT(11914)))
    JumpWhenTrue("Loc_297", equal(LoadResult(0), INT(5255)))
    JUMP('Loc_298')

    Label("Loc_296")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JUMP('Loc_298')

    Label("Loc_297")

    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JUMP('Loc_298')

    Label("Loc_298")

    JumpWhenFalse("Loc_299", LoadVar("VAR_1"))
    Command("Cmd_sound_22", [LoadVar("PARAM_0"), LoadVar("VAR_1")])
    AssignVar("VAR_2", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_299")

    AssignVar("VAR_2", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11485
    set_current_function("PlayGalleryApplause")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(42008), UNDEF(0x0), INT(796), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(42008), UNDEF(0x0), INT(796), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0)],
    )

#Instructions PlayGalleryApplause

    CallFunction("sound_play_se3D", [INT(42008), INT(796), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x114f7
    set_current_function("StopGalleryApplause")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(42008), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(42008), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions StopGalleryApplause

    CallFunction("sound_stop_se", [INT(42008), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11521
    set_current_function("SelectCharacter")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select a character.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select an opponent.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select two characters.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select two opponents.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select a character.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select an opponent.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select two characters.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Please select two opponents.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SelectCharacter

    AssignVar("VAR_4", INT(-1))
    WriteAtIndex("VAR_4", index="PARAM_1")
    AssignVar("VAR_4", INT(-1))
    WriteAtIndex("VAR_4", index="PARAM_0")
    AssignVar("VAR_4", INT(-1))
    WriteAtIndex("VAR_4", index="PARAM_3")
    AssignVar("VAR_4", INT(-1))
    WriteAtIndex("VAR_4", index="PARAM_2")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(-1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(-1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(-1))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])

    Label("Loc_326")

    JumpWhenFalse("Loc_300", INT(1))
    CallFunction("SelectCharacter_ResetAllChrLF", [])
    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_9")
    AssignVar("VAR_9", LoadVar("VAR_4"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_301", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_302", equal(LoadResult(0), INT(1)))
    JUMP('Loc_303')

    Label("Loc_301")


    Label("Loc_307")

    JumpWhenFalse("Loc_304", or3(lowerthan(LoadVar2("PARAM_1"), INT(0)), lowerthan(LoadVar2("PARAM_3"), INT(0))))
    JumpWhenFalse("Loc_305", lowerthan(LoadVar2("PARAM_1"), INT(0)))
    CallFunction("SelectCharacter_ResetAllChrLF", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Please select a character.', INT(16), INT(22)])
    CallFunction("SelectCharacter_SelectPlayer", [INT(1), INT(0), INT(-1), LoadInt(-20), INT(1)])
    AssignVar("VAR_9", LoadResult(0))
    WriteAtIndex("VAR_9", index="PARAM_1")
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    JumpWhenFalse("Loc_305", lowerthan(LoadVar2("PARAM_1"), INT(0)))
    AssignVar("VAR_9", INT(1))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    JUMP('Loc_304')

    Label("Loc_305")

    JumpWhenFalse("Loc_306", lowerthan(LoadVar2("PARAM_3"), INT(0)))
    Command("Cmd_text_08", [INT(65535), '<C1>Please select an opponent.', INT(16), INT(22)])
    CallFunction("SelectCharacter_SelectPlayer", [INT(1), INT(1), INT(-1), LoadInt(-20), INT(1)])
    AssignVar("VAR_9", LoadResult(0))
    WriteAtIndex("VAR_9", index="PARAM_3")
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    JumpWhenFalse("Loc_306", lowerthan(LoadVar2("PARAM_3"), INT(0)))
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_1")
    JUMP('Loc_307')

    Label("Loc_306")

    JUMP('Loc_307')

    Label("Loc_304")

    JUMP('Loc_303')

    Label("Loc_302")


    Label("Loc_324")

    JumpWhenFalse("Loc_303", INT(1))
    CallFunction("SelectCharacter_ResetAllChrLF", [])
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_1")
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_0")
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_3")
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_2")
    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")
    Command("Cmd_text_08", [INT(65535), '<C1>Please select two characters.', INT(16), INT(22)])

    Label("Loc_314")

    JumpWhenFalse("Loc_308", or3(lowerthan(LoadVar2("PARAM_1"), INT(0)), lowerthan(LoadVar2("PARAM_0"), INT(0))))
    CallFunction("SelectCharacter_SelectPlayer", [INT(1), INT(0), LoadVar2("PARAM_1"), LoadInt(-20), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_9")
    JumpWhenFalse("Loc_309", greateroreq(LoadVar("VAR_5"), INT(0)))
    JumpWhenFalse("Loc_310", greaterthan(LoadVar("VAR_6"), INT(0)))
    AssignVar("VAR_9", LoadVar("VAR_5"))
    WriteAtIndex("VAR_9", index="PARAM_0")
    JUMP('Loc_311')

    Label("Loc_310")

    AssignVar("VAR_9", LoadVar("VAR_5"))
    WriteAtIndex("VAR_9", index="PARAM_1")

    Label("Loc_311")

    AssignVar("VAR_9", add(LoadVar("VAR_6"), INT(1)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")
    JUMP('Loc_312')

    Label("Loc_309")

    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_0")
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_1")
    AssignVar("VAR_9", subtract(LoadVar("VAR_6"), INT(1)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")

    Label("Loc_312")

    JumpWhenFalse("Loc_313", or3(lowerthan(LoadVar("VAR_6"), INT(0)), greateroreq(LoadVar("VAR_6"), INT(2))))
    JUMP('Loc_308')

    Label("Loc_313")

    JUMP('Loc_314')

    Label("Loc_308")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    JumpWhenFalse("Loc_315", lowerthan(LoadVar("VAR_6"), INT(0)))
    JUMP('Loc_303')

    Label("Loc_315")

    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")
    Command("Cmd_text_08", [INT(65535), '<C1>Please select two opponents.', INT(16), INT(22)])

    Label("Loc_322")

    JumpWhenFalse("Loc_316", or3(lowerthan(LoadVar2("PARAM_3"), INT(0)), lowerthan(LoadVar2("PARAM_2"), INT(0))))
    CallFunction("SelectCharacter_SelectPlayer", [INT(1), INT(1), LoadVar2("PARAM_3"), LoadInt(-20), INT(1)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_9")
    JumpWhenFalse("Loc_317", greateroreq(LoadVar("VAR_5"), INT(0)))
    JumpWhenFalse("Loc_318", greaterthan(LoadVar("VAR_6"), INT(0)))
    AssignVar("VAR_9", LoadVar("VAR_5"))
    WriteAtIndex("VAR_9", index="PARAM_2")
    JUMP('Loc_319')

    Label("Loc_318")

    AssignVar("VAR_9", LoadVar("VAR_5"))
    WriteAtIndex("VAR_9", index="PARAM_3")

    Label("Loc_319")

    AssignVar("VAR_9", add(LoadVar("VAR_6"), INT(1)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")
    JUMP('Loc_320')

    Label("Loc_317")

    CallFunction("SelectCharacter_ResetChrLF", [INT(1), LoadVar2("PARAM_3")])
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_2")
    AssignVar("VAR_9", INT(-1))
    WriteAtIndex("VAR_9", index="PARAM_3")
    AssignVar("VAR_9", subtract(LoadVar("VAR_6"), INT(1)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")

    Label("Loc_320")

    JumpWhenFalse("Loc_321", or3(lowerthan(LoadVar("VAR_6"), INT(0)), greateroreq(LoadVar("VAR_6"), INT(2))))
    JUMP('Loc_316')

    Label("Loc_321")

    JUMP('Loc_322')

    Label("Loc_316")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    JumpWhenFalse("Loc_323", or2(or2(or2(greateroreq(LoadVar2("PARAM_1"), INT(0)), greateroreq(LoadVar2("PARAM_0"), INT(0))), greateroreq(LoadVar2("PARAM_3"), INT(0))), greateroreq(LoadVar2("PARAM_2"), INT(0))))
    JUMP('Loc_303')

    Label("Loc_323")

    JUMP('Loc_324')

    Label("Loc_303")

    JumpWhenFalse("Loc_325", or3(or3(greateroreq(LoadVar2("PARAM_1"), INT(0)), greateroreq(LoadVar2("PARAM_0"), INT(0))), LoadVar("VAR_8")))
    JUMP('Loc_300')

    Label("Loc_325")

    JUMP('Loc_326')

    Label("Loc_300")

    CallFunction("mes_reset_coordinate", [])
    JumpWhenFalse("Loc_327", or2(greateroreq(LoadVar2("PARAM_1"), INT(0)), greateroreq(LoadVar2("PARAM_3"), INT(0))))
    AssignVar("VAR_9", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_327")

    AssignVar("VAR_9", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c53
    set_current_function("SelectCharacter_ResetAllChrLF")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(175), UNDEF(0x0)],
    )

#Instructions SelectCharacter_ResetAllChrLF

    CallFunction("reset_flag_range", [INT(160), INT(175)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c83
    set_current_function("SelectCharacter_ResetChrLF")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SelectCharacter_ResetChrLF

    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("SelectCharacter_GetChrLF", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("reset_flag", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11cd1
    set_current_function("SelectCharacter_GetChrLF")
#Instructions SelectCharacter_GetChrLF

    AssignVar("VAR_2", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_328", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_329", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_330", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_331", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_332", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_333", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_334", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_335", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_336", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_337", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_338", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_339", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_340", equal(LoadResult(0), INT(19)))
    JUMP('Loc_341')

    Label("Loc_328")

    AssignVar("VAR_2", INT(160))
    SAVERESULT(0)
    Return()

    Label("Loc_329")

    AssignVar("VAR_2", INT(161))
    SAVERESULT(0)
    Return()

    Label("Loc_330")

    AssignVar("VAR_2", INT(162))
    SAVERESULT(0)
    Return()

    Label("Loc_331")

    AssignVar("VAR_2", INT(163))
    SAVERESULT(0)
    Return()

    Label("Loc_332")

    AssignVar("VAR_2", INT(164))
    SAVERESULT(0)
    Return()

    Label("Loc_333")

    AssignVar("VAR_2", INT(165))
    SAVERESULT(0)
    Return()

    Label("Loc_334")

    AssignVar("VAR_2", INT(166))
    SAVERESULT(0)
    Return()

    Label("Loc_335")

    AssignVar("VAR_2", INT(167))
    SAVERESULT(0)
    Return()

    Label("Loc_336")

    AssignVar("VAR_2", INT(168))
    SAVERESULT(0)
    Return()

    Label("Loc_337")

    AssignVar("VAR_2", INT(169))
    SAVERESULT(0)
    Return()

    Label("Loc_338")

    AssignVar("VAR_2", INT(170))
    SAVERESULT(0)
    Return()

    Label("Loc_339")

    AssignVar("VAR_2", INT(171))
    SAVERESULT(0)
    Return()

    Label("Loc_340")

    AssignVar("VAR_2", INT(172))
    SAVERESULT(0)
    Return()

    Label("Loc_341")

    AssignVar("VAR_2", INT(175))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11e84
    set_current_function("SelectCharacter_MenuItem")
    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SelectCharacter_MenuItem

    CallFunction("party_is_join", [LoadVar("PARAM_2"), INT(-1)])
    JumpWhenFalse("Loc_342", LoadResult(0))
    CallFunction("party_check_flag", [LoadVar("PARAM_2"), INT(64), INT(-1)])
    JumpWhenFalse("Loc_342", LoadResult(0))
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_342")

    JumpWhenFalse("Loc_343", equal(LoadVar("PARAM_3"), LoadVar("PARAM_2")))
    CallFunction("menu_additem", [LoadVar("PARAM_5"), LoadVar("PARAM_1"), LoadVar("PARAM_2")])
    CallFunction("menu_disable_item", [LoadVar("PARAM_5"), LoadVar("PARAM_2")])
    JUMP('Loc_344')

    Label("Loc_343")

    CallFunction("menu_additem", [LoadVar("PARAM_5"), LoadVar("PARAM_0"), LoadVar("PARAM_2")])

    Label("Loc_344")

    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("SelectCharacter_GetChrLF", [LoadVar("PARAM_4"), LoadVar("PARAM_2")])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("flag", [LoadVar("VAR_6")])
    JumpWhenFalse("Loc_345", LoadResult(0))
    CallFunction("menu_disable_item", [LoadVar("PARAM_5"), LoadVar("PARAM_2")])

    Label("Loc_345")

    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11fc7
    set_current_function("SelectCharacter_SelectPlayer")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), '<s30><I440><s30>ヴァン\u3000', UNDEF(0x0), '\u3000ヴァン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), '<s30><I440><s30>アニエス\u3000', UNDEF(0x0), '\u3000アニエス\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), '<s30><I440><s30>フェリ\u3000', UNDEF(0x0), '\u3000フェリ\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), '<s30><I440><s30>アーロン\u3000', UNDEF(0x0), '\u3000アーロン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), '<s30><I440><s30>ジュディス\u3000', UNDEF(0x0), '\u3000ジュディス\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), '<s30><I440><s30>カトル\u3000', UNDEF(0x0), '\u3000カトル\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), '<s30><I440><s30>リゼット\u3000', UNDEF(0x0), '\u3000リゼット\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0), '<s30><I440><s30>キンケイド\u3000', UNDEF(0x0), '\u3000キンケイド\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(11), UNDEF(0x0), '<s30><I440><s30>エレイン\u3000', UNDEF(0x0), '\u3000エレイン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0), '<s30><I440><s30>シズナ\u3000', UNDEF(0x0), '\u3000シズナ\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0), '<s30><I440><s30>スウィン\u3000', UNDEF(0x0), '\u3000スウィン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0), '<s30><I440><s30>ナーディア\u3000', UNDEF(0x0), '\u3000ナーディア\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(19), UNDEF(0x0), '<s30><I440><s30>レン\u3000', UNDEF(0x0), '\u3000レン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), '<s30><I440><s30>ヴァン\u3000', UNDEF(0x0), '\u3000ヴァン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), '<s30><I440><s30>アニエス\u3000', UNDEF(0x0), '\u3000アニエス\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), '<s30><I440><s30>フェリ\u3000', UNDEF(0x0), '\u3000フェリ\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), '<s30><I440><s30>アーロン\u3000', UNDEF(0x0), '\u3000アーロン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), '<s30><I440><s30>ジュディス\u3000', UNDEF(0x0), '\u3000ジュディス\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), '<s30><I440><s30>カトル\u3000', UNDEF(0x0), '\u3000カトル\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), '<s30><I440><s30>リゼット\u3000', UNDEF(0x0), '\u3000リゼット\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0), '<s30><I440><s30>キンケイド\u3000', UNDEF(0x0), '\u3000キンケイド\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(11), UNDEF(0x0), '<s30><I440><s30>エレイン\u3000', UNDEF(0x0), '\u3000エレイン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(12), UNDEF(0x0), '<s30><I440><s30>シズナ\u3000', UNDEF(0x0), '\u3000シズナ\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0), '<s30><I440><s30>スウィン\u3000', UNDEF(0x0), '\u3000スウィン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(18), UNDEF(0x0), '<s30><I440><s30>ナーディア\u3000', UNDEF(0x0), '\u3000ナーディア\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(19), UNDEF(0x0), '<s30><I440><s30>レン\u3000', UNDEF(0x0), '\u3000レン\u3000', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SelectCharacter_SelectPlayer

    CallFunction("menu_create", [LoadVar("PARAM_4"), INT(0), INT(11), INT(28)])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(0), '<s30><I440><s30>ヴァン\u3000', '\u3000ヴァン\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(1), '<s30><I440><s30>アニエス\u3000', '\u3000アニエス\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(2), '<s30><I440><s30>フェリ\u3000', '\u3000フェリ\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(3), '<s30><I440><s30>アーロン\u3000', '\u3000アーロン\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(10), '<s30><I440><s30>ジュディス\u3000', '\u3000ジュディス\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(4), '<s30><I440><s30>カトル\u3000', '\u3000カトル\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(6), '<s30><I440><s30>リゼット\u3000', '\u3000リゼット\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(9), '<s30><I440><s30>キンケイド\u3000', '\u3000キンケイド\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(11), '<s30><I440><s30>エレイン\u3000', '\u3000エレイン\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(12), '<s30><I440><s30>シズナ\u3000', '\u3000シズナ\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(17), '<s30><I440><s30>スウィン\u3000', '\u3000スウィン\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(18), '<s30><I440><s30>ナーディア\u3000', '\u3000ナーディア\u3000'])
    CallFunction("SelectCharacter_MenuItem", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), INT(19), '<s30><I440><s30>レン\u3000', '\u3000レン\u3000'])
    CallFunction("menu_set_cursor_pos", [LoadVar("PARAM_4"), LoadVar2("PARAM_1")])
    JumpWhenFalse("Loc_346", LoadVar("PARAM_0"))
    CallFunction("menu_open", [LoadVar("PARAM_4"), INT(-1), INT(-1), INT(1), ''])
    JUMP('Loc_347')

    Label("Loc_346")

    CallFunction("menu_open", [LoadVar("PARAM_4"), INT(-1), INT(-1), INT(0), ''])

    Label("Loc_347")

    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("menu_wait", [LoadVar("PARAM_4")])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_close", [LoadVar("PARAM_4")])
    CallFunction("menu_is_canceled", [LoadVar("PARAM_4")])
    JumpWhenFalse("Loc_348", LoadResult(0))
    AssignVar("VAR_6", INT(-1))
    SAVERESULT(0)
    Return()

    Label("Loc_348")

    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("SelectCharacter_GetChrLF", [LoadVar("PARAM_3"), LoadVar("VAR_5")])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("set_flag", [LoadVar("VAR_6")])
    AssignVar("VAR_7", LoadVar("VAR_5"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x123c7
    set_current_function("GetEnemyID")
#Instructions GetEnemyID

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_349", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_350", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_351", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_352", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_353", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_354", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_355", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_356", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_357", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_358", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_359", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_360", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_361", equal(LoadResult(0), INT(19)))
    JUMP('Loc_362')

    Label("Loc_349")

    AssignVar("VAR_1", INT(10))
    SAVERESULT(0)
    Return()

    Label("Loc_350")

    AssignVar("VAR_1", INT(11))
    SAVERESULT(0)
    Return()

    Label("Loc_351")

    AssignVar("VAR_1", INT(12))
    SAVERESULT(0)
    Return()

    Label("Loc_352")

    AssignVar("VAR_1", INT(13))
    SAVERESULT(0)
    Return()

    Label("Loc_353")

    AssignVar("VAR_1", INT(17))
    SAVERESULT(0)
    Return()

    Label("Loc_354")

    AssignVar("VAR_1", INT(14))
    SAVERESULT(0)
    Return()

    Label("Loc_355")

    AssignVar("VAR_1", INT(15))
    SAVERESULT(0)
    Return()

    Label("Loc_356")

    AssignVar("VAR_1", INT(16))
    SAVERESULT(0)
    Return()

    Label("Loc_357")

    AssignVar("VAR_1", INT(18))
    SAVERESULT(0)
    Return()

    Label("Loc_358")

    AssignVar("VAR_1", INT(19))
    SAVERESULT(0)
    Return()

    Label("Loc_359")

    AssignVar("VAR_1", INT(20))
    SAVERESULT(0)
    Return()

    Label("Loc_360")

    AssignVar("VAR_1", INT(21))
    SAVERESULT(0)
    Return()

    Label("Loc_361")

    AssignVar("VAR_1", INT(22))
    SAVERESULT(0)
    Return()

    Label("Loc_362")

    AssignVar("VAR_1", INT(65535))
    SAVERESULT(0)
    Return()

    compile()

script()