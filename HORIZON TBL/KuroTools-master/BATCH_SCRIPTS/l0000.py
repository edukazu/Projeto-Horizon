from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l0000",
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
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SET_CAR_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CN_11_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_11_00_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_11_00_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_11_00_03_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "EMO_BIKHATE",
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
	name= "EVENT_END_MAP_CHANGE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EV_02C_21_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_21_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_21_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_21_03_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_27_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_27_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_03_00_END",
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
	name= "MoveCar_L0000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L0000_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L0000_EV04_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L0000_Night",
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
	name= "PTRT_ERASE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_LOAD",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(0.0)],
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
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_adjust_motion_speed_by_move_to_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_dynamic_bone_move_sensitivity",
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
	name= "chr_set_move_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0xa)],
	output_args = [''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_shadow_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_wind_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "chr_wait_move",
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
	name= "event_reset_allskip",
	input_args  = [],
	output_args = [],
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
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_reset_loop_move",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_start_loop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "mapjump_open",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1)],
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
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
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_create_layout",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_play_layout_anime",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_scale",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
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
#original file addr: 0xa744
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
#original file addr: 0xa756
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
#original file addr: 0xa76c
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
#original file addr: 0xa782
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
#original file addr: 0xa798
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
#original file addr: 0xa7c2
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
#original file addr: 0xa7dd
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
#original file addr: 0xa7f8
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
#original file addr: 0xa81d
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
#original file addr: 0xa83d
    set_current_function("chr_look_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_pos

    Command("Cmd_characters_06", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa867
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
#original file addr: 0xa882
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
#original file addr: 0xa8b6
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
#original file addr: 0xa8e0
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
#original file addr: 0xa8f6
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
#original file addr: 0xa911
    set_current_function("chr_set_move_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_easing

    Command("Cmd_characters_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa931
    set_current_function("chr_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_color

    Command("Cmd_characters_14", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa965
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
#original file addr: 0xa98f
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
#original file addr: 0xa9af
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
#original file addr: 0xa9de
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
#original file addr: 0xaa0d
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
#original file addr: 0xaa3c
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
#original file addr: 0xaa61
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
#original file addr: 0xaa86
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
#original file addr: 0xaaa1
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
#original file addr: 0xaac6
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
#original file addr: 0xaaeb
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
#original file addr: 0xab01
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
#original file addr: 0xab0e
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
#original file addr: 0xab47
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
#original file addr: 0xab62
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
#original file addr: 0xab74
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
#original file addr: 0xab8a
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
#original file addr: 0xab97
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
#original file addr: 0xabad
    set_current_function("map_start_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_start_loop_move

    Command("Cmd_map_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xabc8
    set_current_function("map_reset_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

#Instructions map_reset_loop_move

    Command("Cmd_map_1F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xabd5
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
#original file addr: 0xabf0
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
#original file addr: 0xac15
    set_current_function("chr_set_pointlight_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_enable

    Command("Cmd_characters_32", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac35
    set_current_function("chr_set_pointlight_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(51), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_param

    Command("Cmd_characters_33", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac87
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
#original file addr: 0xaca2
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
#original file addr: 0xacc2
    set_current_function("chr_set_dynamic_bone_move_sensitivity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_move_sensitivity

    Command("Cmd_characters_62", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xacdd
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
#original file addr: 0xad11
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad50
    set_current_function("chr_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_chr

    Command("Cmd_characters_8C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad7f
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
#original file addr: 0xad91
    set_current_function("chr_set_wind_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(162), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_wind_influence

    Command("Cmd_characters_A2", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xadb6
    set_current_function("chr_adjust_motion_speed_by_move_to_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(163), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_adjust_motion_speed_by_move_to_speed

    Command("Cmd_characters_A3", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xade0
    set_current_function("chr_set_shadow_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_shadow_offset

    Command("Cmd_characters_C7", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xadfb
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
#original file addr: 0xae12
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
#original file addr: 0xae2d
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
#original file addr: 0xae4c
    set_current_function("EVENT_END_MAP_CHANGE")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndMapChange', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_END_MAP_CHANGE

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunctionFromAnotherScript("system", "OnEventEndMapChange", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae7a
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
#original file addr: 0xae92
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
#original file addr: 0xaeb6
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
#original file addr: 0xaec3
    set_current_function("event_reset_allskip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

#Instructions event_reset_allskip

    Command("Cmd_event_1B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaed0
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
#original file addr: 0xaef0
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
#original file addr: 0xaefd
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
#original file addr: 0xaf13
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
#original file addr: 0xaf29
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
#original file addr: 0xaf4e
    set_current_function("mes_set_auto")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_auto

    Command("Cmd_text_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaf64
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
#original file addr: 0xafa4
    set_current_function("portrait_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create

    Command("Cmd_portraits_00", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xafd8
    set_current_function("portrait_show")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_show

    Command("Cmd_portraits_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xafee
    set_current_function("portrait_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_alpha

    Command("Cmd_portraits_05", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb013
    set_current_function("portrait_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_pos

    Command("Cmd_portraits_07", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb03d
    set_current_function("portrait_set_scale")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_scale

    Command("Cmd_portraits_08", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb067
    set_current_function("portrait_create_layout")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create_layout

    Command("Cmd_portraits_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb082
    set_current_function("portrait_play_layout_anime")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_play_layout_anime

    Command("Cmd_portraits_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0a2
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
#original file addr: 0xb0b8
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
#original file addr: 0xb0d8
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
#original file addr: 0xb0fd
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
#original file addr: 0xb118
    set_current_function("CROSS_FADE")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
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
#original file addr: 0xb158
    set_current_function("DOF_ON")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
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
#original file addr: 0xb206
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
#original file addr: 0xb23c
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_RESET

    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_look_dir", [LoadVar("PARAM_1"), FLOAT(0.0), FLOAT(0.0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb285
    set_current_function("PARTY_FACE")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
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
#original file addr: 0xbe60
    set_current_function("CHR_SHOW")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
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
#original file addr: 0xbe9f
    set_current_function("CHR_ERASE")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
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
#original file addr: 0xbede
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbf20
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_SHOW

    CallFunction("portrait_set_pos", [LoadVar("PARAM_3"), INT(1024), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [LoadVar("PARAM_3")])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(1.0), LoadVar("PARAM_2"), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_1"), INT(0), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), INT(1), INT(1), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc00b
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc03b
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_CAR_RIDE

    CallFunction("chr_set_wind_influence", [LoadVar("PARAM_6"), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [LoadVar("PARAM_6"), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc0fb
    set_current_function("Init")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = ['t_npc_l0000', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(13400), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(13401), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(13403), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(13404), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(16485), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(16486), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(16489), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(16490), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_l0000'])
    CallFunction("flag", [INT(13400)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(13401)])
    AssignVar("VAR_0", isfalse(or2(TopVar("VAR_0"), isfalse(LoadResult(0)))))
    CallFunction("flag", [INT(13403)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(13404)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(or2(TopVar("VAR_1"), isfalse(LoadResult(0))))))
    CallFunction("flag", [INT(16485)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(16486)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(or2(TopVar("VAR_1"), isfalse(LoadResult(0))))))
    CallFunction("flag", [INT(16489)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(16490)])
    JumpWhenFalse("Loc_38", or2(TopVar("VAR_0"), isfalse(or2(TopVar("VAR_1"), isfalse(LoadResult(0))))))
    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])

    Label("Loc_38")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc200
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc218
    set_current_function("MoveCar_L0000")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions MoveCar_L0000

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.8999998569488525)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc5a5
    set_current_function("MoveCar_L0000_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

#Instructions MoveCar_L0000_2

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc85a
    set_current_function("MoveCar_L0000_Night")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions MoveCar_L0000_Night

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.8999998569488525)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xca37
    set_current_function("MoveCar_L0000_EV04_03_00")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

#Instructions MoveCar_L0000_EV04_03_00

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.8999998569488525)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.5999999046325684)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcf08
    set_current_function("EV_02C_21_01")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(546), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.368999481201172), UNDEF(0x0), FLOAT(3.8249998092651367), UNDEF(0x0), FLOAT(52.006988525390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.166999816894531), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0), FLOAT(37.46199035644531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'layout/ev_directing.lay', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_2c32', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_2c32_01', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'g00obj08', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(7.756999969482422), UNDEF(0x0), FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(36.115997314453125), UNDEF(0x0), FLOAT(179.95794677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'red', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.173999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.366998672485352), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(55.0), UNDEF(0x0), FLOAT(179.95794677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-4.364999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(63.7869873046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-4.364999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(56.61399841308594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55015', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.536998748779297), UNDEF(0x0), FLOAT(1.36899995803833), UNDEF(0x0), FLOAT(42.66999816894531), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.173999786376953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(41.7919921875), UNDEF(0x0), FLOAT(11.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(60000), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.673999786376953), UNDEF(0x0), FLOAT(1.5869998931884766), UNDEF(0x0), FLOAT(42.33099365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.444999694824219), UNDEF(0x0), FLOAT(-104.99600219726562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4270000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(5.327999114990234), UNDEF(0x0), FLOAT(5.572999954223633), UNDEF(0x0), FLOAT(54.707000732421875), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35068), UNDEF(0x0), '<C8>Heehee. Sounds awful suspicious to me. Though I', UNDEF(0x0), INT(10), UNDEF(0x0), "might believe you if I'm allowed to help you twice a", UNDEF(0x0), INT(10), UNDEF(0x0), 'month at minimum!', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35069), UNDEF(0x0), "<C8>Also...I've got a delicious Andalucía winter tart.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Limited edition.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35070), UNDEF(0x0), "<C8>You can share it with Dad. I'll brew your coffee while", UNDEF(0x0), INT(10), UNDEF(0x0), 'you chat away.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.451999664306641), UNDEF(0x0), FLOAT(1.4789996147155762), UNDEF(0x0), FLOAT(41.9639892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.914997100830078), UNDEF(0x0), FLOAT(120.64498901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.311999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[9998]#M_0#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.468999862670898), UNDEF(0x0), FLOAT(5.48499870300293), UNDEF(0x0), FLOAT(54.839996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.404998779296875), UNDEF(0x0), FLOAT(17.125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.907999038696289), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'blue', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-4.364999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-46.60699462890625), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-4.364999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-53.779998779296875), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.206998825073242), UNDEF(0x0), FLOAT(0.8949999809265137), UNDEF(0x0), FLOAT(46.22499084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2139997482299805), UNDEF(0x0), FLOAT(1.686999797821045), UNDEF(0x0), FLOAT(36.373992919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1059999465942383), UNDEF(0x0), FLOAT(1.4609999656677246), UNDEF(0x0), FLOAT(46.386993408203125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_21_01

    CallFunction("EVENT_BEGIN", [INT(546)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.368999481201172), FLOAT(3.8249998092651367), FLOAT(52.006988525390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(11.166999816894531), FLOAT(1.4529995918273926), FLOAT(37.46199035644531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("portrait_create_layout", [INT(0), 'layout/ev_directing.lay'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_2c32'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_2c32_01'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'g00obj08', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("chr_set_flag", [INT(1), INT(2)])
    CallFunction("chr_set_flag", [INT(10002), INT(16)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("portrait_play_layout_anime", [INT(0), 'open', FLOAT(3.0)])
    CallFunction("chr_set_flag", [INT(40801), INT(16)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(7.756999969482422), FLOAT(-0.006999999284744263), FLOAT(36.115997314453125), FLOAT(179.95794677734375)])
    CallFunction("chr_play_animeclip", [INT(40801), 'red', FLOAT(0.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010'])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(5.173999786376953), FLOAT(0.0), FLOAT(-4.366998672485352), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(10.0), FLOAT(-0.006999999284744263), FLOAT(55.0), FLOAT(179.95794677734375)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(-4.364999771118164), FLOAT(-0.0), FLOAT(63.7869873046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(-4.364999771118164), FLOAT(-0.0), FLOAT(56.61399841308594), FLOAT(180.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55015', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.3999999761581421), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(5.0), FLOAT(3.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(5.536998748779297), FLOAT(1.36899995803833), FLOAT(42.66999816894531), INT(6), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(10002), FLOAT(5.173999786376953), FLOAT(-0.0), FLOAT(41.7919921875), FLOAT(11.0), INT(0), INT(0)])
    CallFunction("chr_adjust_motion_speed_by_move_to_speed", [INT(10002), FLOAT(0.0), FLOAT(10.0), FLOAT(0.0), FLOAT(3.0)])
    CallFunction("chr_set_move_easing", [INT(10002), INT(0), FLOAT(3.5)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(60000)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(40507), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(10002)])
    CallFunction("chr_set_animeclip_speed", [INT(10002), INT(0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.673999786376953), FLOAT(1.5869998931884766), FLOAT(42.33099365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.444999694824219), FLOAT(-104.99600219726562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4270000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40505), FLOAT(-10.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(0), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(5.327999114990234), FLOAT(5.572999954223633), FLOAT(54.707000732421875), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("sound_stop_se", [INT(40505), INT(1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(1), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(35068), '<C8>Hihi. Parece bem suspeito pra mim. Embora eu', INT(10), 'possa acreditar em você se me deixar te ajudar duas', INT(10), 'vezes por mês, no mínimo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(1), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(35069), '<C8>Além disso... tenho uma torta de inverno de Andalucía deliciosa.', INT(10), 'Edição limitada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(35070), '<C8>Você pode dividir com o Papai. Vou passar seu café enquanto', INT(10), 'vocês conversam.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.451999664306641), FLOAT(1.4789996147155762), FLOAT(41.9639892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.914997100830078), FLOAT(120.64498901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.311999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("sound_play_se", [INT(40505), FLOAT(-10.0), FLOAT(1.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(0), '#E[9998]#M_0#B[3]'])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(15), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(0), '#E[1]#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(40505), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(5.468999862670898), FLOAT(5.48499870300293), FLOAT(54.839996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.404998779296875), FLOAT(17.125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.907999038696289), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_play_animeclip", [INT(40801), 'blue', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(40862), FLOAT(-4.364999771118164), FLOAT(0.0), FLOAT(-46.60699462890625), FLOAT(15.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40862), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40863), FLOAT(-4.364999771118164), FLOAT(0.0), FLOAT(-53.779998779296875), FLOAT(15.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40863), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(0), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.206998825073242), FLOAT(0.8949999809265137), FLOAT(46.22499084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.2139997482299805), FLOAT(1.686999797821045), FLOAT(36.373992919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.1059999465942383), FLOAT(1.4609999656677246), FLOAT(46.386993408203125), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv55010'])
    CallFunction("chr_move_forward", [INT(10002), FLOAT(200.0), FLOAT(15.0), INT(0), INT(0)])
    CallFunction("chr_adjust_motion_speed_by_move_to_speed", [INT(10002), FLOAT(0.0), FLOAT(10.0), FLOAT(0.0), FLOAT(3.0)])
    CallFunction("chr_set_move_easing", [INT(10002), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(40503), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(4)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_se", [INT(40503), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe0f9
    set_current_function("EV_02C_21_01_END")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_21_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe11d
    set_current_function("EV_02C_21_03")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(548), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(3.238999366760254), UNDEF(0x0), FLOAT(0.45699989795684814), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.288997650146484), UNDEF(0x0), FLOAT(-14.64699935913086), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.868999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniLightOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1329994201660156), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(0.560999870300293), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5779995918273926), UNDEF(0x0), FLOAT(-8.312000274658203), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.868999481201172), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35084), UNDEF(0x0), "Like I was sayin' before, since we've got an early day", UNDEF(0x0), INT(10), UNDEF(0x0), "tomorrow, I'm just plannin' on takin' a quick spin", UNDEF(0x0), INT(10), UNDEF(0x0), 'around town.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35085), UNDEF(0x0), "I'll give the bulletin boards a look-see, but I don't", UNDEF(0x0), INT(10), UNDEF(0x0), 'expect much of anything.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9039998054504395), UNDEF(0x0), FLOAT(1.5159997940063477), UNDEF(0x0), FLOAT(0.4490000009536743), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6479997634887695), UNDEF(0x0), FLOAT(-101.0159912109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2839999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L[#70s10[autoL0]]#G[2]#M_2#B[03]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35086), UNDEF(0x0), 'But, hey, you sure about this?', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10[autoE0]]#M_2#B[30[autoB0]]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35087), UNDEF(0x0), "Doesn't seem like much of a present to me.", UNDEF(0x0), INT(10), UNDEF(0x0), "More like makin' you work the night shift.", UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6669998168945312), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(0.3619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.740997314453125), UNDEF(0x0), FLOAT(142.8349609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8650000095367432), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9729998111724854), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35088), UNDEF(0x0), "I'm sure. See, it's...rather than a physical item...", UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_4#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[P]#M_0#B_0#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#60s4#250w#50s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35089), UNDEF(0x0), 'The thing I wanted most from you...are good', UNDEF(0x0), INT(10), UNDEF(0x0), "memories of the time we've spent together.", UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7699999809265137), UNDEF(0x0), FLOAT(1.5889997482299805), UNDEF(0x0), FLOAT(0.5049998760223389), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.522998809814453), UNDEF(0x0), FLOAT(-112.07699584960938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8959999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_4#M[2]#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35090), UNDEF(0x0), '(...)', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M[G+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7890000343322754), UNDEF(0x0), FLOAT(1.5989999771118164), UNDEF(0x0), FLOAT(0.5019998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.356998443603516), UNDEF(0x0), FLOAT(178.60296630859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6510000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9#100w0[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35091), UNDEF(0x0), "Well, then. In that case, maybe I'll take this", UNDEF(0x0), INT(10), UNDEF(0x0), 'chance to demonstrate how an adult shows', UNDEF(0x0), INT(10), UNDEF(0x0), 'his lady friend a night on the town.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35092), UNDEF(0x0), "It'll be a fair bit more stimulatin' than the typical", UNDEF(0x0), INT(10), UNDEF(0x0), 'kinda dates you might have with your classmates.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3929996490478516), UNDEF(0x0), FLOAT(1.4639997482299805), UNDEF(0x0), FLOAT(0.3179999589920044), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.96099853515625), UNDEF(0x0), FLOAT(114.83200073242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[E]#M[2]#B_0#H[2]', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0#H[2]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35093), UNDEF(0x0), "S-Stimulating...? Oh, but, umm, I've never even been", UNDEF(0x0), INT(10), UNDEF(0x0), 'on a date before, so...!', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L[10[autoL0]]#G[2]#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35094), UNDEF(0x0), 'Huh? For real?', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35095), UNDEF(0x0), 'Think of this as practice, then. That way, when it', UNDEF(0x0), INT(10), UNDEF(0x0), "really happens, you can act like you know what you're", UNDEF(0x0), INT(10), UNDEF(0x0), "doin'.", UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.005000114440918), UNDEF(0x0), FLOAT(1.5149998664855957), UNDEF(0x0), FLOAT(0.37199997901916504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.758999824523926), UNDEF(0x0), FLOAT(-104.00799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.181999683380127), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[9]#M_2#B_0#H[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35096), UNDEF(0x0), "I think that's quite enough teasing from you!", UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_A#M_2#B[3]#H[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35097), UNDEF(0x0), '<W600><S3>...Besides, a date with you is a little too...different to be useful', UNDEF(0x0), INT(10), UNDEF(0x0), 'as any kind of reference.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s7M]#M_6#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35098), UNDEF(0x0), "<S5>What's that s'posed to mean?!", UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.233999252319336), UNDEF(0x0), FLOAT(1.495999813079834), UNDEF(0x0), FLOAT(0.6740000247955322), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.201000213623047), UNDEF(0x0), FLOAT(-176.16796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8550000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8619999885559082), UNDEF(0x0), FLOAT(1.1239995956420898), UNDEF(0x0), FLOAT(2.493999481201172), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.120998382568359), UNDEF(0x0), FLOAT(-165.48797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.308998107910156), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[#70s11J]#M[#60sW+4#70s00+501000#60sW+4#70s00+5010#60sW+4#70s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#70s998]#M[#60sW+4#70s00+501000#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_21_03

    CallFunction("EVENT_BEGIN", [INT(548)])
    CallFunction("camera_lookat", [FLOAT(1.3319997787475586), FLOAT(3.238999366760254), FLOAT(0.45699989795684814), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.288997650146484), FLOAT(-14.64699935913086), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.868999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(1), FLOAT(-0.5)])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(1), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("MoveCar_L0000_Night", [])
    Command("SetAnimation", [INT(10002), INT(3), 'AniLightOn', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0), FLOAT(1.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.2109994888305664), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(1.0), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(5.0), FLOAT(6.0), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(1), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(2.1329994201660156), FLOAT(1.4829998016357422), FLOAT(0.560999870300293), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.5779995918273926), FLOAT(-8.312000274658203), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.868999481201172), INT(5), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-20.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', INT(11), INT(35084), 'Como eu tava dizendo, já que a gente acorda cedo', INT(10), 'amanhã, só tô planejando dar um rolê rápido', INT(10), 'pela cidade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', INT(11), INT(35085), 'Vou dar uma olhada nos quadros de avisos, mas não', INT(10), 'espero muita coisa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-20.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(1.9039998054504395), FLOAT(1.5159997940063477), FLOAT(0.4490000009536743), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.6479997634887695), FLOAT(-101.0159912109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2839999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#L[#70s10[autoL0]]#G[2]#M_2#B[03]>', INT(11), INT(35086), 'Mas, ei, tem certeza disso?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10[autoE0]]#M_2#B[30[autoB0]]>', INT(11), INT(35087), 'Não me parece muito um presente.', INT(10), 'Parece mais fazer você trabalhar no turno da noite.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.6669998168945312), FLOAT(1.4829998016357422), FLOAT(0.3619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.740997314453125), FLOAT(142.8349609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8650000095367432), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9729998111724854), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E[9]#M_0#B_0>', INT(11), INT(35088), 'Tenho certeza. Veja, é que... em vez de um item físico...'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_face", [INT(1), '#E_4#M_0#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E[P]#M_0#B_0#H[0]'])
    CallFunction("CHR_LOOK_RESET", [INT(1), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E[#60s4#250w#50s1]#M_0#B_0>', INT(11), INT(35089), 'O que eu mais queria de você... são boas', INT(10), 'memórias do tempo que passamos juntos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.7699999809265137), FLOAT(1.5889997482299805), FLOAT(0.5049998760223389), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.522998809814453), FLOAT(-112.07699584960938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8959999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(5), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_4#M[2]#B[3]>', INT(11), INT(35090), '(...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E[1]#M[G+5]#B_0'])
    CallFunction("chr_look_dir", [INT(0), INT(-15), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(0), '#E[9]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(1.7890000343322754), FLOAT(1.5989999771118164), FLOAT(0.5019998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.356998443603516), FLOAT(178.60296630859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6510000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[9#100w0[autoE0]]#M_0#B_0>', INT(11), INT(35091), 'Bom, então. Nesse caso, talvez eu aproveite esta', INT(10), 'chance para demonstrar como um adulto mostra', INT(10), 'a noite na cidade para sua amiga.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', INT(11), INT(35092), 'Vai ser um pouco mais estimulante que o tipo típico', INT(10), 'de encontros que você teria com seus colegas de classe.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.3929996490478516), FLOAT(1.4639997482299805), FLOAT(0.3179999589920044), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.96099853515625), FLOAT(114.83200073242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(1), '#E[E]#M[2]#B_0#H[2]'])
    CallFunction("CHR_LOOK_RESET", [INT(1), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("EMO_BIKHATE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0#H[2]>', INT(11), INT(35093), 'E-Estimulante...? Ah, mas, hum, eu nunca nem estive', INT(10), 'num encontro antes, então...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#L[10[autoL0]]#G[2]#M_2#B[3]>', INT(11), INT(35094), 'Hã? Sério mesmo?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10[autoE0]]#M_0#B_0>', INT(11), INT(35095), 'Pense nisso como um treino, então. Assim, quando', INT(10), 'acontecer de verdade, você pode agir como se soubesse', INT(10), 'o que tá fazendo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.005000114440918), FLOAT(1.5149998664855957), FLOAT(0.37199997901916504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.758999824523926), FLOAT(-104.00799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.181999683380127), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(1), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(1), '<#E[9]#M_2#B_0#H[1]>', INT(11), INT(35096), 'Acho que já chega de provocação da sua parte!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_A#M_2#B[3]#H[1]>', INT(11), INT(35097), '<W600><S3>...Além do mais, um encontro com você é um pouco... diferente demais', INT(10), 'para servir de referência.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s7M]#M_6#B[3]>', INT(11), INT(35098), '<S5>O que isso quer dizer?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-10.0), FLOAT(-6.0), FLOAT(-20.0), INT(0)])
    CallFunction("sound_play_se", [INT(40504), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.233999252319336), FLOAT(1.495999813079834), FLOAT(0.6740000247955322), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.201000213623047), FLOAT(-176.16796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8550000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8619999885559082), FLOAT(1.1239995956420898), FLOAT(2.493999481201172), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.120998382568359), FLOAT(-165.48797607421875), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.308998107910156), INT(5), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(0), ''])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E[#70s11J]#M[#60sW+4#70s00+501000#60sW+4#70s00+5010#60sW+4#70s0]#B_0'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E[#70s998]#M[#60sW+4#70s00+501000#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_se", [INT(40504), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf4df
    set_current_function("EV_02C_21_03_END")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>With Agnès in tow, you will go around checking', UNDEF(0x0), INT(10), UNDEF(0x0), 'several districts in order.', UNDEF(0x0), INT(10), UNDEF(0x0), '(You may also return to previous districts.)', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0)],
    )

#Instructions EV_02C_21_03_END

    CallFunction("event_reset_allskip", [])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Com a Agnès junto, você irá verificar', INT(10), 'vários distritos em ordem.', INT(10), '(Você também pode retornar aos distritos anteriores.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("set_flag", [INT(27)])
    CallFunction("mapjump_open", [INT(1), INT(0)])
    CallFunction("reset_flag", [INT(27)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_39"))
    CallFunction("global_work", [INT(28)])
    CallFunctionWithoutReturnAddr("EVENT_END_MAP_CHANGE", [LoadResult(0)])

    Label("Loc_39")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf70d
    set_current_function("EV_02C_27_00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(557), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.303999900817871), UNDEF(0x0), FLOAT(1.9659996032714844), UNDEF(0x0), FLOAT(-1.0789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.351999282836914), UNDEF(0x0), FLOAT(5.955999374389648), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.334999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniLightOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5720000267028809), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(-1.1009998321533203), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0720000267028809), UNDEF(0x0), FLOAT(9.83599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.179999351501465), UNDEF(0x0), FLOAT(1.50600004196167), UNDEF(0x0), FLOAT(0.37599992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06799998879432678), UNDEF(0x0), FLOAT(108.95599365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2579998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.608999252319336), UNDEF(0x0), FLOAT(1.4569997787475586), UNDEF(0x0), FLOAT(0.35199999809265137), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4559998512268066), UNDEF(0x0), FLOAT(107.08697509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.810999870300293), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.048999786376953), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.293998718261719), UNDEF(0x0), FLOAT(1.3449997901916504), UNDEF(0x0), FLOAT(-1.489999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.629999160766602), UNDEF(0x0), FLOAT(1.4629998207092285), UNDEF(0x0), FLOAT(-3.930999755859375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.489999771118164), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(-10.754997253417969), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_27_00

    CallFunction("EVENT_BEGIN", [INT(557)])
    CallFunction("camera_lookat", [FLOAT(1.303999900817871), FLOAT(1.9659996032714844), FLOAT(-1.0789999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.351999282836914), FLOAT(5.955999374389648), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.334999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(1), FLOAT(-0.5)])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(1), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.2109994888305664), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniLightOn', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(-1), FLOAT(1.0)])
    CallFunction("MoveCar_L0000_Night", [])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(1), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("camera_lookat", [FLOAT(1.5720000267028809), FLOAT(1.4839997291564941), FLOAT(-1.1009998321533203), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.0720000267028809), FLOAT(9.83599853515625), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("chr_look_dir", [INT(1), INT(0), INT(20), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.179999351501465), FLOAT(1.50600004196167), FLOAT(0.37599992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.06799998879432678), FLOAT(108.95599365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2579998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.608999252319336), FLOAT(1.4569997787475586), FLOAT(0.35199999809265137), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.4559998512268066), FLOAT(107.08697509765625), FLOAT(-0.0), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.810999870300293), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEvWait', INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.048999786376953), FLOAT(1.419999599456787), FLOAT(0.03999999165534973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.293998718261719), FLOAT(1.3449997901916504), FLOAT(-1.489999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.629999160766602), FLOAT(1.4629998207092285), FLOAT(-3.930999755859375), INT(5), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.489999771118164), FLOAT(0.75), FLOAT(-10.754997253417969), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    CallFunction("wait", [FLOAT(3.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1001f
    set_current_function("EV_02C_27_00_END")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_27_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10043
    set_current_function("EV_04_02_00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1007), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.698997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_02_00

    CallFunction("EVENT_BEGIN", [INT(1007)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.698997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101ea
    set_current_function("EV_04_02_00_END")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_02_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1020e
    set_current_function("EV_04_03_00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1011), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.892000198364258), UNDEF(0x0), FLOAT(3.7799997329711914), UNDEF(0x0), FLOAT(-0.9409999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2729997634887695), UNDEF(0x0), FLOAT(-1.055999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.541000366210938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vcar063', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0501', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr5501', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0521', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0500b', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0502', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0510', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5510', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0511', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5513', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0731', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleTeutiwa', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleTonton', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleWait3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleTalk4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleOtosiyori2', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.6899998188018799), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.9790000915527344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.996999740600586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.052000045776367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(13.712997436523438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(96.73199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(13.389999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(88.68399047851562), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(14.088996887207031), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(107.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(13.840999603271484), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(88.2449951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(13.444999694824219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(96.32998657226562), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(13.2239990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(86.74197387695312), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(14.07699966430664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(86.72799682617188), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(13.765998840332031), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(86.81298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(13.71099853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(69.3079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(16.429000854492188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(14.944000244140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(323.990966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9549999237060547), UNDEF(0x0), FLOAT(1.2239999771118164), UNDEF(0x0), FLOAT(-5.425998687744141), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6469998359680176), UNDEF(0x0), FLOAT(-12.215999603271484), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.968997955322266), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5100), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.729999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0), FLOAT(-7.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.047998428344727), UNDEF(0x0), FLOAT(-166.97900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.552999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3259992599487305), UNDEF(0x0), FLOAT(1.0179996490478516), UNDEF(0x0), FLOAT(-17.868995666503906), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.288000106811523), UNDEF(0x0), FLOAT(-158.73895263671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.346999168395996), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1489992141723633), UNDEF(0x0), FLOAT(1.0839996337890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.727998733520508), UNDEF(0x0), FLOAT(151.16094970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1779999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.947999954223633), UNDEF(0x0), FLOAT(1.0829997062683105), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.167999267578125), UNDEF(0x0), FLOAT(157.760986328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1779999732971191), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M[#60sW+4#70s00+50010#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_8#M[#70sX2322X232X232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4600000381469727), UNDEF(0x0), FLOAT(1.5419998168945312), UNDEF(0x0), FLOAT(-6.661998748779297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.028999328613281), UNDEF(0x0), FLOAT(-160.45599365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9470000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.415999412536621), UNDEF(0x0), FLOAT(1.5390000343322754), UNDEF(0x0), FLOAT(-6.645999908447266), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.8699951171875), UNDEF(0x0), FLOAT(0.1369999647140503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2009997367858887), UNDEF(0x0), FLOAT(1.0349998474121094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.358993530273438), UNDEF(0x0), FLOAT(1.6380000114440918), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(60), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(41625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.423999786376953), UNDEF(0x0), FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(63.43798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.295999526977539), UNDEF(0x0), FLOAT(-111.36398315429688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.429999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.530999183654785), UNDEF(0x0), FLOAT(1.5260000228881836), UNDEF(0x0), FLOAT(63.537994384765625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.535999298095703), UNDEF(0x0), FLOAT(-112.60397338867188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6710000038146973), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.9790000915527344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(63.06498718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.052000045776367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(73.64999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[#70s3]#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_03_00

    CallFunction("EVENT_BEGIN", [INT(1011)])
    CallFunction("camera_lookat", [FLOAT(4.892000198364258), FLOAT(3.7799997329711914), FLOAT(-0.9409999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2729997634887695), FLOAT(-1.055999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.541000366210938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(118), '', '', INT(0)])
    CallFunction("chr_create", [INT(123), '', '', INT(0)])
    CallFunction("chr_create", [INT(127), '', '', INT(0)])
    CallFunction("chr_create", [INT(128), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vcar063', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0501', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr5501', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0521', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0500b', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0502', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr0510', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr5510', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr0511', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr5513', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0731', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(118), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(123), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(127), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(128), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40308), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40309), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("MoveCar_L0000_EV04_03_00", [])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(123), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(127), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(128), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_2#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(2), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(3), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(6), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(10), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(5), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(159), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40551), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(118), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(123), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(127), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(128), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(11), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40301), INT(16)])
    CallFunction("chr_set_flag", [INT(40302), INT(16)])
    CallFunction("chr_set_flag", [INT(40303), INT(16)])
    CallFunction("chr_set_flag", [INT(40304), INT(16)])
    CallFunction("chr_set_flag", [INT(40305), INT(16)])
    CallFunction("chr_set_flag", [INT(40306), INT(16)])
    CallFunction("chr_set_flag", [INT(40307), INT(16)])
    CallFunction("chr_set_flag", [INT(40308), INT(16)])
    CallFunction("chr_set_flag", [INT(40309), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40451), INT(16)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk2', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(5), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(159), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(123), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(118), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(11), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(127), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(128), FLOAT(-0.5)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40305)])
    CallFunction("CHR_ERASE", [INT(40306)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("CHR_ERASE", [INT(40308)])
    CallFunction("CHR_ERASE", [INT(40309)])
    CallFunction("CHR_ERASE", [INT(40451)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniMobIdleSowasowa'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniMobIdleTeutiwa'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniMobIdleTonton'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniMobIdleWait3'])
    Command("SetAnimation", [INT(40308), INT(2), 'AniMobIdleTalk4'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniMobIdleWait2'])
    Command("SetAnimation", [INT(40309), INT(2), 'AniEvUdegumiFLoop'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvTekosiLoop'])
    Command("SetAnimation", [INT(40303), INT(2), 'AniMobIdleOtosiyori2'])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(5), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.009999997913837433), INT(0), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(159), INT(10002), 'Ride_Point8', 'AniSitWait', INT(0), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(118), INT(40551), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(123), INT(40551), 'Ride_Point1', 'AniEv55020', FLOAT(0.8499999046325684), FLOAT(-0.04999999701976776), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(40551), 'Ride_Point1', 'AniEv55020', FLOAT(0.8499999046325684), INT(0), FLOAT(-0.6899998188018799)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(127), INT(40551), 'Ride_Point1', 'AniEv55020', FLOAT(0.44999992847442627), INT(0), FLOAT(-0.6999998092651367)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(128), INT(40551), 'Ride_Point1', 'AniEv55020', FLOAT(0.0), INT(0), FLOAT(-0.6999998092651367)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.9790000915527344), FLOAT(0.0), FLOAT(-6.996999740600586), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.052000045776367), FLOAT(0.0), subtract(FLOAT(3.5879993438720703), INT(22)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(13.712997436523438), FLOAT(0.0), add(FLOAT(37.89898681640625), INT(23)), FLOAT(96.73199462890625)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(13.389999389648438), FLOAT(0.0), add(FLOAT(37.17799377441406), INT(23)), FLOAT(88.68399047851562)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(14.088996887207031), FLOAT(0.0), add(FLOAT(39.058990478515625), INT(23)), FLOAT(107.19598388671875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(13.840999603271484), FLOAT(0.0), add(FLOAT(36.114990234375), INT(23)), FLOAT(88.2449951171875)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(13.444999694824219), FLOAT(0.0), add(FLOAT(38.56999206542969), INT(23)), FLOAT(96.32998657226562)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(13.2239990234375), FLOAT(0.0), add(FLOAT(36.355987548828125), INT(23)), FLOAT(86.74197387695312)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(14.07699966430664), FLOAT(0.0), add(FLOAT(36.87799072265625), INT(23)), FLOAT(86.72799682617188)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(13.765998840332031), FLOAT(0.0), add(FLOAT(35.37599182128906), INT(23)), FLOAT(86.81298828125)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(13.71099853515625), FLOAT(0.0), add(FLOAT(34.709991455078125), INT(23)), FLOAT(69.3079833984375)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(16.429000854492188), FLOAT(-0.0), add(FLOAT(35.72898864746094), INT(23)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(14.944000244140625), FLOAT(0.0), add(FLOAT(34.42900085449219), INT(23)), FLOAT(323.990966796875)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(118), INT(0)])
    CallFunction("chr_look_chr", [INT(127), INT(118), INT(0)])
    CallFunction("chr_look_chr", [INT(128), INT(118), INT(0)])
    CallFunction("chr_look_chr", [INT(123), INT(118), INT(0)])
    CallFunction("chr_look_chr", [INT(40308), INT(40309), INT(0)])
    CallFunction("chr_look_chr", [INT(40309), INT(40308), INT(0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(5.0), FLOAT(3.0), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_pointlight_param", [INT(40551), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(0.1199999749660492), FLOAT(5.0), FLOAT(3.0), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_pointlight_param", [INT(40552), FLOAT(2.0), FLOAT(1.299999713897705), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(1.0), FLOAT(20.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_pointlight_enable", [INT(40552), INT(1), ''])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(2), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(3), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(6), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(10), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(5), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(159), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(4), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(123), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(118), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(11), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(127), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(128), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(3.9549999237060547), FLOAT(1.2239999771118164), FLOAT(-5.425998687744141), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6469998359680176), FLOAT(-12.215999603271484), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.968997955322266), INT(5), INT(3), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5100), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-10.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40503), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.729999542236328), FLOAT(1.309999942779541), FLOAT(-7.75), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.047998428344727), FLOAT(-166.97900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.552999496459961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.3259992599487305), FLOAT(1.0179996490478516), FLOAT(-17.868995666503906), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.288000106811523), FLOAT(-158.73895263671875), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.346999168395996), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(40503), FLOAT(0.2999999523162842)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-10.0), INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("chr_set_pointlight_enable", [INT(40551), INT(1), ''])
    CallFunction("camera_lookat", [FLOAT(3.1489992141723633), FLOAT(1.0839996337890625), subtract(FLOAT(2.86199951171875), INT(22)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.727998733520508), FLOAT(151.16094970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1779999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.947999954223633), FLOAT(1.0829997062683105), subtract(FLOAT(2.8940000534057617), INT(22)), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.167999267578125), FLOAT(157.760986328125), FLOAT(-0.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1779999732971191), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11), '#E_2#M[#60sW+4#70s00+50010#60sW+4#70s00+5010]#B_0'])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("chr_face", [INT(118), '#E_8#M[#70sX2322X232X232X2]#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(3.4600000381469727), FLOAT(1.5419998168945312), FLOAT(-6.661998748779297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.028999328613281), FLOAT(-160.45599365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9470000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.415999412536621), FLOAT(1.5390000343322754), FLOAT(-6.645999908447266), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(0), INT(5), INT(30), FLOAT(0.5999999046325684)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-60.0), FLOAT(-60.0), FLOAT(-10.0), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(16.8699951171875), FLOAT(0.1369999647140503), add(FLOAT(34.80400085449219), INT(23)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.2009997367858887), FLOAT(1.0349998474121094), add(FLOAT(30.399993896484375), INT(23)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(16.358993530273438), FLOAT(1.6380000114440918), add(FLOAT(36.54399108886719), INT(23)), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B[3]'])
    CallFunction("chr_look_dir", [INT(0), INT(5), INT(60), FLOAT(0.5999999046325684)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("CHR_SHOW", [INT(40303)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("CHR_SHOW", [INT(40305)])
    CallFunction("CHR_SHOW", [INT(40306)])
    CallFunction("CHR_SHOW", [INT(40307)])
    CallFunction("CHR_SHOW", [INT(40308)])
    CallFunction("CHR_SHOW", [INT(40309)])
    CallFunction("CHR_SHOW", [INT(40451)])
    CallFunction("CHR_ERASE", [INT(40870)])
    CallFunction("CHR_ERASE", [INT(40871)])
    CallFunction("CHR_ERASE", [INT(40872)])
    CallFunction("chr_move_forward", [INT(10002), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41625), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-10.0), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.423999786376953), FLOAT(1.550999641418457), FLOAT(63.43798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.295999526977539), FLOAT(-111.36398315429688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.429999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.530999183654785), FLOAT(1.5260000228881836), FLOAT(63.537994384765625), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.535999298095703), FLOAT(-112.60397338867188), FLOAT(-0.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6710000038146973), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.5), FLOAT(0.5)])
    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(10002), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.9790000915527344), FLOAT(0.0), FLOAT(63.06498718261719), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.052000045776367), FLOAT(0.0), FLOAT(73.64999389648438), FLOAT(0.0)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40305)])
    CallFunction("CHR_ERASE", [INT(40306)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("CHR_ERASE", [INT(40308)])
    CallFunction("CHR_ERASE", [INT(40309)])
    CallFunction("CHR_ERASE", [INT(40451)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(0), '#E[#70s3]#M_2#B[3]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12b9c
    set_current_function("EV_04_03_00_END")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_03_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12bc0
    set_current_function("CN_11_00_01")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(3201), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.983999252319336), UNDEF(0x0), FLOAT(1.305999755859375), UNDEF(0x0), FLOAT(-0.10799998044967651), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.341999053955078), UNDEF(0x0), FLOAT(-173.0789794921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.013999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7849998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.46999990940093994), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.413999557495117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(-0.1499999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E[5]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKaiwaSimple', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.064999580383301), UNDEF(0x0), FLOAT(1.305999755859375), UNDEF(0x0), FLOAT(-0.6309998035430908), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.341999053955078), UNDEF(0x0), FLOAT(-173.0789794921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), 'So, where do you wanna start, Yumes?', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.73799991607666), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(0.31999993324279785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1009998321533203), UNDEF(0x0), FLOAT(112.54299926757812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2300000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(46.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(116), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "Hmmm... I wanna look at all kindsa stuff, so let's go", UNDEF(0x0), INT(10), UNDEF(0x0), 'to the Marché!', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), 'Works for me! Heh. Reminds me of when we bought', UNDEF(0x0), INT(10), UNDEF(0x0), 'your bike.', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_11_00_01

    CallFunction("EVENT_BEGIN", [INT(3201)])
    CallFunction("camera_lookat", [FLOAT(3.983999252319336), FLOAT(1.305999755859375), FLOAT(-0.10799998044967651), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.341999053955078), FLOAT(-173.0789794921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.013999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(116), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(116), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(1), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7849998474121094), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(0.46999990940093994), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.413999557495117), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(116), INT(10002), 'Ride_Point2', 'AniSitWait', FLOAT(0.009999997913837433), FLOAT(-0.1499999761581421), FLOAT(0.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniRun', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(116), '#E[5]#M[4]#B_0'])
    Command("SetAnimation", [INT(116), INT(2), 'AniEvKaiwaSimple', INT(-1), FLOAT(1.0)])
    CallFunction("MoveCar_L0000", [])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("chr_set_pointlight_param", [INT(10002), INT(0), INT(1), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), FLOAT(4.0), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(116), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(2.064999580383301), FLOAT(1.305999755859375), FLOAT(-0.6309998035430908), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.341999053955078), FLOAT(-173.0789794921875), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-9.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B[3]>', 'Então, por onde você quer começar, Yumes?'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-4.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.73799991607666), FLOAT(1.5349998474121094), FLOAT(0.31999993324279785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.1009998321533203), FLOAT(112.54299926757812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2300000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(46.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniWait', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(116), INT(2), 'AniEvGyuSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(116), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(116), '<#E_4#M_4#B_0>', 'Hmmm... eu quero ver todo tipo de coisa, então vamos', INT(10), 'para o Marché!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_4#M_4#B_0>', 'Por mim beleza! Heh. Me lembra de quando compramos', INT(10), 'sua bicicleta.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x133d3
    set_current_function("CN_11_00_01_END")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_11_00_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13424
    set_current_function("CN_11_00_03")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(3203), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.199996948242188), UNDEF(0x0), FLOAT(179.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.258998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7849998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.46999990940093994), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.413999557495117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(-0.1499999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#E[0]#M[0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.756999969482422), UNDEF(0x0), FLOAT(1.3509998321533203), UNDEF(0x0), FLOAT(-0.7119998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.961999893188477), UNDEF(0x0), FLOAT(100.11898803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.927000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.065999984741211), UNDEF(0x0), FLOAT(1.3509998321533203), UNDEF(0x0), FLOAT(0.2979999780654907), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.446000099182129), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0), FLOAT(0.4169999361038208), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.427999496459961), UNDEF(0x0), FLOAT(-134.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Never did end up buying anything in the Marché', UNDEF(0x0), INT(10), UNDEF(0x0), 'back then...', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B[4]>', UNDEF(0x0), "But I take it you've got an idea of what you're looking", UNDEF(0x0), INT(10), UNDEF(0x0), 'for?', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(116), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), 'Yup! After thinking a whole bunch about what Agnès', UNDEF(0x0), INT(10), UNDEF(0x0), 'likes, I remembered something!', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_11_00_03

    CallFunction("EVENT_BEGIN", [INT(3203)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.199996948242188), FLOAT(179.199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.258998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(116), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(116), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(1), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7849998474121094), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(0.46999990940093994), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.413999557495117), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(116), INT(10002), 'Ride_Point2', 'AniSitWait', FLOAT(0.009999997913837433), FLOAT(-0.1499999761581421), FLOAT(0.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniRun', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(116), '#E[0]#M[0]#B_0'])
    CallFunction("chr_look_chr", [INT(116), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("MoveCar_L0000", [])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("chr_set_pointlight_param", [INT(10002), INT(0), INT(1), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), FLOAT(4.0), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(116), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(2.756999969482422), FLOAT(1.3509998321533203), FLOAT(-0.7119998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.961999893188477), FLOAT(100.11898803710938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.927000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.065999984741211), FLOAT(1.3509998321533203), FLOAT(0.2979999780654907), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-9.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-9.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.446000099182129), FLOAT(1.4529995918273926), FLOAT(0.4169999361038208), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.427999496459961), FLOAT(-134.2979736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0369997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(41.09999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniWait', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'A gente acabou nunca comprando nada no Marché', INT(10), 'naquela época...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B[4]>', 'Mas imagino que você tenha uma ideia do que está', INT(10), 'procurando?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(116), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(116), '<#E[5]#M_0#B_0>', 'Sim! Depois de pensar um montão sobre o que a Agnès', INT(10), 'gosta, lembrei de uma coisa!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13c67
    set_current_function("CN_11_00_03_END")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_11_00_03_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()