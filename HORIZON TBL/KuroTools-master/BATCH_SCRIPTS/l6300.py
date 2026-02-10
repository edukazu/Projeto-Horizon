from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l6300",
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
	name= "CHR_SET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEvRideBikeWait', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CN_15_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_15_00_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_15_00_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_15_00_03_END",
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
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_HIYAASE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_PA",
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
	name= "EMO_WAIT",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EV_03C_15_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03C_15_00_END",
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
	name= "QSV321_08_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_08_00_END",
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
	name= "SHOW_EYECATCH",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_change_skin",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_wait_emotion",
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
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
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
	name= "portrait_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "ui_chr_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(300), INT(540), FLOAT(1.0)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xa82c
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
#original file addr: 0xa83e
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
#original file addr: 0xa854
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
#original file addr: 0xa87e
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
#original file addr: 0xa899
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
#original file addr: 0xa8b4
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
#original file addr: 0xa8d9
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
#original file addr: 0xa8f9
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
#original file addr: 0xa923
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
#original file addr: 0xa93e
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
#original file addr: 0xa968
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
#original file addr: 0xa983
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
#original file addr: 0xa9a3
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
#original file addr: 0xa9d2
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
#original file addr: 0xaa01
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
#original file addr: 0xaa30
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
#original file addr: 0xaa55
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
#original file addr: 0xaa7a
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
#original file addr: 0xaa95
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
#original file addr: 0xaaab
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
#original file addr: 0xaad0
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
#original file addr: 0xaaf5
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
#original file addr: 0xab0b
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
#original file addr: 0xab18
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
#original file addr: 0xab51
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
#original file addr: 0xab6c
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
#original file addr: 0xab82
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
#original file addr: 0xab8f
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
#original file addr: 0xabaa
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
#original file addr: 0xabc5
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
#original file addr: 0xabea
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
#original file addr: 0xac0a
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
#original file addr: 0xac5c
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
#original file addr: 0xac7c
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
#original file addr: 0xac97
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
#original file addr: 0xacb7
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
#original file addr: 0xacd2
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
#original file addr: 0xaced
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
#original file addr: 0xad21
    set_current_function("chr_wait_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_emotion

    Command("Cmd_characters_8A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad37
    set_current_function("EMO_PA")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad76
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xadb5
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xadf4
    set_current_function("EMO_TEN")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae33
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae72
    set_current_function("EMO_WAIT")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WAIT

    CallFunction("chr_wait_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae91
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
#original file addr: 0xaec0
    set_current_function("chr_change_skin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(158), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_change_skin

    Command("Cmd_characters_9E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaee0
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
#original file addr: 0xaf05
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
#original file addr: 0xaf20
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
#original file addr: 0xaf3b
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
#original file addr: 0xaf79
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
#original file addr: 0xaf98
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
#original file addr: 0xafb0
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
#original file addr: 0xafd4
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
#original file addr: 0xafe1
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
#original file addr: 0xafee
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
#original file addr: 0xb00e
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
#original file addr: 0xb01b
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
#original file addr: 0xb031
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
#original file addr: 0xb04c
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
#original file addr: 0xb08c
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
#original file addr: 0xb0c0
    set_current_function("portrait_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_release

    Command("Cmd_portraits_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0d6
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
#original file addr: 0xb0ec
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
#original file addr: 0xb111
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
#original file addr: 0xb13b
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
#original file addr: 0xb165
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
#original file addr: 0xb17b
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
#original file addr: 0xb19b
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
#original file addr: 0xb1c0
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
#original file addr: 0xb1ea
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
#original file addr: 0xb200
    set_current_function("CROSS_FADE")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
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
#original file addr: 0xb240
    set_current_function("DOF_ON")
    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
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
#original file addr: 0xb2ee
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
#original file addr: 0xb324
    set_current_function("CHR_SHOW")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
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
#original file addr: 0xb363
    set_current_function("CHR_ERASE")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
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
#original file addr: 0xb3a2
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb3e4
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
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
#original file addr: 0xb4cf
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb4ff
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_5")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_3")

    CallFunction("portrait_set_pos", [INT(30), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_release", [INT(30)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb759
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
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
#original file addr: 0xb819
    set_current_function("CHR_SET_BIKE_RIDE")
    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_BIKE_RIDE

    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb899
    set_current_function("Init")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8bd
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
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
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_6", isfalse(LoadResult(0)))

    Label("Loc_6")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb910
    set_current_function("LPST_setting")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_7", LoadResult(0))

    Label("Loc_7")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb935
    set_current_function("OBJECT_setting")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_8", LoadResult(0))

    Label("Loc_8")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb95a
    set_current_function("EV_03C_15_00")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(941), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3679999113082886), UNDEF(0x0), FLOAT(2.288999557495117), UNDEF(0x0), FLOAT(1.5289998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.5989990234375), UNDEF(0x0), FLOAT(2.572999954223633), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.767999649047852), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3c15', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'veh0108', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '#E_0#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), '#E_8#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniLightOn', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.1329994201660156), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(2.2819995880126953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.452999114990234), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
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
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), INT(40862), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010_2', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), INT(40862), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020_2', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), INT(40862), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), INT(188), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.362998962402344), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(5100), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9449999332427979), UNDEF(0x0), FLOAT(0.679999828338623), UNDEF(0x0), FLOAT(-2.7880001068115234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(0.6549999713897705), UNDEF(0x0), FLOAT(2.7899999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9549999237060547), UNDEF(0x0), FLOAT(1.5959997177124023), UNDEF(0x0), FLOAT(-1.2369999885559082), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.859999656677246), UNDEF(0x0), FLOAT(1.5149998664855957), UNDEF(0x0), FLOAT(-0.5329999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.555999755859375), UNDEF(0x0), FLOAT(177.73699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7309999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36882), UNDEF(0x0), "That was Aaron's abi?!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(31103), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s98[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36883), UNDEF(0x0), 'Surprised he was able to evade the debt collectors', UNDEF(0x0), INT(10), UNDEF(0x0), 'long enough to show up.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s98[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36884), UNDEF(0x0), "Heard the guy spends most of his time hoppin' town", UNDEF(0x0), INT(10), UNDEF(0x0), 'to town to avoid debt collectors. Surprised he', UNDEF(0x0), INT(10), UNDEF(0x0), "managed to evade 'em long enough to show up.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36885), UNDEF(0x0), '<C1>Rrgh...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.434999465942383), UNDEF(0x0), FLOAT(1.126999855041504), UNDEF(0x0), FLOAT(-9.795997619628906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4489998817443848), UNDEF(0x0), FLOAT(121.43698120117188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9039998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9779999256134033), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[#70s2]#M_2#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8299999237060547), UNDEF(0x0), FLOAT(1.1399998664855957), UNDEF(0x0), FLOAT(-9.687000274658203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.503999710083008), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(-8.878997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7829999923706055), UNDEF(0x0), FLOAT(1.185999870300293), UNDEF(0x0), FLOAT(-9.645000457763672), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c0428', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(31103), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36886), UNDEF(0x0), "Hah. It's a pleasure, Arkride Solutions. Was", UNDEF(0x0), INT(10), UNDEF(0x0), "wonderin' when I'd get to meet the rest of you.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.030999183654785), UNDEF(0x0), FLOAT(1.1429996490478516), UNDEF(0x0), FLOAT(-9.744998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.32899999618530273), UNDEF(0x0), FLOAT(-104.88299560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0879998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E[98[autoE8]]#M_4#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36887), UNDEF(0x0), 'Man, you work with some real cuties, Ronnie!', UNDEF(0x0), INT(10), UNDEF(0x0), 'And you even got a celebrity in the mix?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_J#M_4#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36888), UNDEF(0x0), "Your old man's practically green with envy!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1379995346069336), UNDEF(0x0), FLOAT(1.2799997329711914), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.990997314453125), UNDEF(0x0), FLOAT(-7.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6700000762939453), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(-0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(188), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36889), UNDEF(0x0), "<C1><S5>Can't you go two seconds without running", UNDEF(0x0), INT(10), UNDEF(0x0), 'your mouth?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36890), UNDEF(0x0), "<C1>It's like you've learned nothing from what happened", UNDEF(0x0), INT(10), UNDEF(0x0), 'in the capital!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.359999656677246), UNDEF(0x0), FLOAT(1.1419997215270996), UNDEF(0x0), FLOAT(-10.015998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5909996032714844), UNDEF(0x0), FLOAT(-151.84295654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9629998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(107), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0>', UNDEF(0x0), 'Cao, what the hell is Heiyue even doing with', UNDEF(0x0), INT(10), UNDEF(0x0), 'this loser?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "I mean, he owes everyone money, he's on the run all", UNDEF(0x0), INT(10), UNDEF(0x0), 'the time...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), "Wait, you're not making him work as your chauffeur,", UNDEF(0x0), INT(10), UNDEF(0x0), 'are you?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8480000495910645), UNDEF(0x0), FLOAT(1.1929998397827148), UNDEF(0x0), FLOAT(-9.635997772216797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.6889996528625488), UNDEF(0x0), FLOAT(-114.2030029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9139997959136963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E[G]#M_4#B_0>', UNDEF(0x0), "Oh, if only he'd have set me up at a nice host club.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_2#M_4#B[3]>', UNDEF(0x0), "Maybe I could've even made my acting debut at", UNDEF(0x0), INT(10), UNDEF(0x0), 'Kowloon Pictures—', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.231999397277832), UNDEF(0x0), FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(-9.73299789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.031000137329102), UNDEF(0x0), FLOAT(120.95700073242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7749998569488525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[#70s7M]#M_2#B_0>', UNDEF(0x0), '<W600><S5>Stop. Talking.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Fine...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.346999168395996), UNDEF(0x0), FLOAT(1.174999713897705), UNDEF(0x0), FLOAT(-10.64699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.052000045776367), UNDEF(0x0), FLOAT(1.0819997787475586), UNDEF(0x0), FLOAT(-10.004997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.25), UNDEF(0x0), FLOAT(1.1279997825622559), UNDEF(0x0), FLOAT(-10.520999908447266), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), '*sigh* The guy racked up some serious debt a decade', UNDEF(0x0), INT(10), UNDEF(0x0), "or two ago. Ended up leaving Langport 'cause of it—", UNDEF(0x0), INT(10), UNDEF(0x0), 'and his wife and kid, too...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), INT(188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "Yuefa was his wife's name. And fortunately, she was", UNDEF(0x0), INT(10), UNDEF(0x0), 'an actress at the Eastern Theater—meaning she made', UNDEF(0x0), INT(10), UNDEF(0x0), 'much more than he ever did.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'In that sense, perhaps it was better that he left, no?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9079999923706055), UNDEF(0x0), FLOAT(1.175999641418457), UNDEF(0x0), FLOAT(-9.726997375488281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.776998519897461), UNDEF(0x0), FLOAT(-158.36895751953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7300000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_E#M_4#B[3]>', UNDEF(0x0), "C-Couldn't agree more, Master Cao!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_8#M_4#B[3]>', UNDEF(0x0), "I had no one left to turn to in Langport. Would've", UNDEF(0x0), INT(10), UNDEF(0x0), 'asked the Lu family for help, but they always', UNDEF(0x0), INT(10), UNDEF(0x0), 'had this look in their eye when I came around...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), "You freakin'...", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2119998931884766), UNDEF(0x0), FLOAT(1.4379997253417969), UNDEF(0x0), FLOAT(-0.25999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6969995498657227), UNDEF(0x0), FLOAT(-166.208984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5809998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '...Maybe all the back-and-forth is their way of', UNDEF(0x0), INT(10), UNDEF(0x0), 'bonding?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[4#50wG]#M_0#B_0>', UNDEF(0x0), "I'd like to think so. But don't let Aaron hear you", UNDEF(0x0), INT(10), UNDEF(0x0), 'say that.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2669992446899414), UNDEF(0x0), FLOAT(1.4539999961853027), UNDEF(0x0), FLOAT(0.343999981880188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.73699951171875), UNDEF(0x0), FLOAT(113.99099731445312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.060999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1449999809265137), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), "I know Leroy's been forced into this job to repay his", UNDEF(0x0), INT(10), UNDEF(0x0), 'debts and all, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "...The reason he's really here—it's got something to", UNDEF(0x0), INT(10), UNDEF(0x0), 'do with all those people missing from Heiyue,', UNDEF(0x0), INT(10), UNDEF(0x0), "doesn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), FLOAT(2.2899999618530273), UNDEF(0x0), FLOAT(0.9139997959136963), UNDEF(0x0), FLOAT(-8.993999481201172), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(2.2899999618530273), UNDEF(0x0), FLOAT(0.9139997959136963), UNDEF(0x0), FLOAT(-8.993999481201172), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1329994201660156), UNDEF(0x0), FLOAT(1.2749996185302734), UNDEF(0x0), FLOAT(1.1069998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.73699951171875), UNDEF(0x0), FLOAT(16.550994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1349997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2279996871948242), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_E#M[2]#B_0>', UNDEF(0x0), '<K><C1>...!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR><C1>This guy...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.158999443054199), UNDEF(0x0), FLOAT(1.1939997673034668), UNDEF(0x0), FLOAT(-9.785999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.422999382019043), UNDEF(0x0), FLOAT(126.71099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7779998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8409998416900635), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E[1]#M_A#B_0><K>', UNDEF(0x0), "That's correct.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.932999610900879), UNDEF(0x0), FLOAT(1.1929998397827148), UNDEF(0x0), FLOAT(-10.580997467041016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.936999797821045), UNDEF(0x0), FLOAT(177.3909912109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8859999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9029998779296875), UNDEF(0x0), FLOAT(1.191999912261963), UNDEF(0x0), FLOAT(-10.58199691772461), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(1.240999698638916), UNDEF(0x0), FLOAT(1.1009998321533203), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "As you're aware, Heiyue has been conducting an", UNDEF(0x0), INT(10), UNDEF(0x0), 'investigation on the disappearances of Eastern people', UNDEF(0x0), INT(10), UNDEF(0x0), 'across Zemuria.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'While doing so, however, we also came across intel', UNDEF(0x0), INT(10), UNDEF(0x0), 'regarding these masked individuals and that device', UNDEF(0x0), INT(10), UNDEF(0x0), 'of theirs.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), INT(188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9719996452331543), UNDEF(0x0), FLOAT(1.2100000381469727), UNDEF(0x0), FLOAT(-9.70199966430664), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.167999267578125), UNDEF(0x0), FLOAT(1.2699999809265137), UNDEF(0x0), FLOAT(-9.05099868774414), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8929996490478516), UNDEF(0x0), FLOAT(1.184000015258789), UNDEF(0x0), FLOAT(-9.673999786376953), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'And who might we find snooping around this specific', UNDEF(0x0), INT(10), UNDEF(0x0), 'intel but Leroy himself.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'At first, I suspected him of being under their', UNDEF(0x0), INT(10), UNDEF(0x0), 'influence—or perhaps even one of the villains in', UNDEF(0x0), INT(10), UNDEF(0x0), 'question.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_E#M_2#B_0><KR>', UNDEF(0x0), 'Wha...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5199995040893555), UNDEF(0x0), FLOAT(1.4659996032714844), UNDEF(0x0), FLOAT(-0.7349998950958252), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.48799991607666016), UNDEF(0x0), FLOAT(158.04095458984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Given your usage of the past tense, are we to assume', UNDEF(0x0), INT(10), UNDEF(0x0), 'you no longer hold these suspicions?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_6#M_0#B_0>', UNDEF(0x0), "...Because he knows the Vestiges' true identities,", UNDEF(0x0), INT(10), UNDEF(0x0), "doesn't he?", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.030999183654785), UNDEF(0x0), FLOAT(1.1119999885559082), UNDEF(0x0), FLOAT(-9.18499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.031997680664062), UNDEF(0x0), FLOAT(-0.8789999485015869), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1939997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9869999885559082), UNDEF(0x0), FLOAT(1.1119999885559082), UNDEF(0x0), FLOAT(-9.203998565673828), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.06999999284744263), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '#E[9]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8269996643066406), UNDEF(0x0), FLOAT(1.190000057220459), UNDEF(0x0), FLOAT(-9.576000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.690999984741211), UNDEF(0x0), FLOAT(1.125), UNDEF(0x0), FLOAT(-9.240997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8439998626708984), UNDEF(0x0), FLOAT(1.190000057220459), UNDEF(0x0), FLOAT(-9.616996765136719), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_8#M_4#B[7]>', UNDEF(0x0), '...Heh. You got me.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "It's just a hunch, really—and to be frank, it's got", UNDEF(0x0), INT(10), UNDEF(0x0), 'nothing to do with anyone but me. Especially not', UNDEF(0x0), INT(10), UNDEF(0x0), 'Ronnie.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'After all, unless I can confirm his true identity with', UNDEF(0x0), INT(10), UNDEF(0x0), "my own two eyes, I'll never be able to face Yuefa in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the afterlife...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0><KR>', UNDEF(0x0), 'You gotta be kidding me...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2189998626708984), UNDEF(0x0), FLOAT(1.4470000267028809), UNDEF(0x0), FLOAT(0.12299999594688416), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.43299996852874756), UNDEF(0x0), FLOAT(-149.51800537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.175999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2719998359680176), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'What does that mean...?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Was there another reason he left Langport? Besides', UNDEF(0x0), INT(10), UNDEF(0x0), 'debt?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0169992446899414), UNDEF(0x0), FLOAT(1.5099997520446777), UNDEF(0x0), FLOAT(-0.8399999141693115), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9129996299743652), UNDEF(0x0), FLOAT(160.52197265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9679999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0739994049072266), UNDEF(0x0), FLOAT(1.5069999694824219), UNDEF(0x0), FLOAT(-0.8199999332427979), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Perhaps this has something to do with the man who', UNDEF(0x0), INT(10), UNDEF(0x0), "showed us a glimpse of the Gekka school's true", UNDEF(0x0), INT(10), UNDEF(0x0), 'strength...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0><K>', UNDEF(0x0), 'The red mask from the video, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Now that I think about it, guess he did have the same', UNDEF(0x0), INT(10), UNDEF(0x0), "hair color as Aaron and Leroy, didn't he?", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0>', UNDEF(0x0), 'Oh...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<C1>Haha. Who's to say.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.601999282836914), UNDEF(0x0), FLOAT(1.120999813079834), UNDEF(0x0), FLOAT(-9.897998809814453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7269999980926514), UNDEF(0x0), FLOAT(115.802001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1299996376037598), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.631999969482422), UNDEF(0x0), FLOAT(1.121999740600586), UNDEF(0x0), FLOAT(-9.836997985839844), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[#70s1]#M[#70s2+4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.628999710083008), UNDEF(0x0), FLOAT(1.1459999084472656), UNDEF(0x0), FLOAT(-9.840999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.566999435424805), UNDEF(0x0), FLOAT(179.8819580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6949999332427979), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'Doubt a piece of trash like you has any good', UNDEF(0x0), INT(10), UNDEF(0x0), 'intentions here, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'This is a problem for Arkride Solutions—more than', UNDEF(0x0), INT(10), UNDEF(0x0), 'it is for you or Heiyue.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '#L_0#G[2]#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(1.11899995803833), UNDEF(0x0), FLOAT(-9.830997467041016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.446998596191406), UNDEF(0x0), FLOAT(118.4019775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9409999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0169997215270996), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Not like you seem to have much figured out,', UNDEF(0x0), INT(10), UNDEF(0x0), 'anyway—so just keep your mouth shut and drive,', UNDEF(0x0), INT(10), UNDEF(0x0), 'all right?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Far as I'm aware, it's the least you can do to fill even a", UNDEF(0x0), INT(10), UNDEF(0x0), 'single rege of your obligation to my mother—never', UNDEF(0x0), INT(10), UNDEF(0x0), 'mind the monetary debt.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#L_0#G[2]#M_2#B[3]>', UNDEF(0x0), 'Ronnie...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '#E[3]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8429999351501465), UNDEF(0x0), FLOAT(1.1970000267028809), UNDEF(0x0), FLOAT(-9.64699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.1529998779296875), UNDEF(0x0), FLOAT(-139.63800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.995999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0>', UNDEF(0x0), "All right—how 'bout I drive a little faster, then?!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#L_0#G[3]#M_4#B_0>', UNDEF(0x0), 'Can even pull a few tricks I learned from watching', UNDEF(0x0), INT(10), UNDEF(0x0), "Z1, if you'd like! Boy, do those get the babes going!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0><KR>', UNDEF(0x0), '<S5>Just shut up and follow the pickup,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you bastard!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.346999168395996), UNDEF(0x0), FLOAT(1.179999828338623), UNDEF(0x0), FLOAT(-10.75899887084961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7929997444152832), UNDEF(0x0), FLOAT(127.1619873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0749998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_4#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), '#E_8#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(107), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'My goodness...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E[9]#M_4#B_0>', UNDEF(0x0), "I see the apple doesn't fall far from the tree.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1349992752075195), UNDEF(0x0), FLOAT(1.440000057220459), UNDEF(0x0), FLOAT(-0.6059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.552999496459961), UNDEF(0x0), FLOAT(-145.91796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.935999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0979995727539062), UNDEF(0x0), FLOAT(1.440999984741211), UNDEF(0x0), FLOAT(-0.5809998512268066), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "There's a building up ahead!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.101999282836914), UNDEF(0x0), FLOAT(1.4789996147155762), UNDEF(0x0), FLOAT(-0.2059999704360962), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.646999359130859), UNDEF(0x0), FLOAT(165.24200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2829999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3859996795654297), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K><C1>Is that...?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'One of the most prominent distribution sites in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Republic—the Anchorville Logistics Center.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_15_00

    CallFunction("EVENT_BEGIN", [INT(941)])
    CallFunction("camera_lookat", [FLOAT(0.3679999113082886), FLOAT(2.288999557495117), FLOAT(1.5289998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.5989990234375), FLOAT(2.572999954223633), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.767999649047852), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3c15'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(107), '', '', INT(0)])
    CallFunction("chr_create", [INT(134), '', '', INT(0)])
    CallFunction("chr_create", [INT(188), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'veh0108', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(107), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(134), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(188), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E[3]#M_2#B_0'])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(188), '#E_0#M_4#B_0'])
    CallFunction("chr_face", [INT(107), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(134), '#E_8#M_4#B_0'])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(1), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(19), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(5), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(188), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(134), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(107), FLOAT(-0.5)])
    Command("SetAnimation", [INT(40862), INT(3), 'AniLightOn'])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.1329994201660156), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(2.2819995880126953), FLOAT(0.0), FLOAT(-9.452999114990234), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40862), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(1), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(2), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(6), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(4), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(10), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(19), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(5), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(3), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(188), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(134), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(107), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(19), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(5), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(-1), INT(1), INT(1)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(188), INT(40862), 'Ride_Point1', 'AniEv55010_2', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(40862), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(107), INT(40862), 'Ride_Point3', 'AniEv55020_2', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(134), INT(40862), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40862), INT(2), 'AniEv55010_2', INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), INT(0)])
    CallFunction("chr_look_chr", [INT(134), INT(188), INT(0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_pointlight_param", [INT(40862), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("camera_distance", [FLOAT(5.362998962402344), INT(5), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5100), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9449999332427979), FLOAT(0.679999828338623), FLOAT(-2.7880001068115234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.7199997901916504), FLOAT(0.6549999713897705), FLOAT(2.7899999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.9549999237060547), FLOAT(1.5959997177124023), FLOAT(-1.2369999885559082), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.859999656677246), FLOAT(1.5149998664855957), FLOAT(-0.5329999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.555999755859375), FLOAT(177.73699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7309999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("chr_set_pointlight_enable", [INT(40862), INT(1), ''])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(1), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(19), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(188), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(134), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(107), FLOAT(-0.5)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(2), '<#E_E#M_0#B_0>', INT(11), INT(36882), 'Aquele era o pai do Aaron?!'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(31103)])
    JumpWhenFalse("Loc_9", LoadResult(0))
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s98[autoE8]]#M_0#B_0>', INT(11), INT(36883), 'Surpreso que ele conseguiu despistar os cobradores', INT(10), 'tempo suficiente para aparecer.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_10')

    Label("Loc_9")

    CallFunction("chr_look_pos", [INT(0), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s98[autoE8]]#M_0#B_0>', INT(11), INT(36884), 'Ouvi dizer que o cara passa a maior parte do tempo pulando de cidade', INT(10), 'em cidade pra fugir de cobradores. Surpreso que ele', INT(10), 'conseguiu despistar eles tempo suficiente pra dar as caras.'])
    CallFunction("wait_prompt", [])

    Label("Loc_10")

    Command("Cmd_text_06", [INT(3), '<#E[3]#M_2#B_0>', INT(11), INT(36885), '<C1>Grrr...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(2.434999465942383), FLOAT(1.126999855041504), FLOAT(-9.795997619628906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.4489998817443848), FLOAT(121.43698120117188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9039998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9779999256134033), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(3), '#E[#70s2]#M_2#B[7]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8299999237060547), FLOAT(1.1399998664855957), FLOAT(-9.687000274658203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.503999710083008), FLOAT(1.0809998512268066), FLOAT(-8.878997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7829999923706055), FLOAT(1.185999870300293), FLOAT(-9.645000457763672), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c0428', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("flag", [INT(31103)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    Command("Cmd_text_06", [INT(188), '<#E[5]#M_4#B_0>', INT(11), INT(36886), 'Hah. É um prazer, Soluções Arkride. Tava', INT(10), 'imaginando quando eu ia conhecer o resto de vocês.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_11")

    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.030999183654785), FLOAT(1.1429996490478516), FLOAT(-9.744998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.32899999618530273), FLOAT(-104.88299560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0879998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(188), '<#E[98[autoE8]]#M_4#B[3]>', INT(11), INT(36887), 'Cara, você trabalha com umas gatinhas, Ronnie!', INT(10), 'E tem até uma celebridade no meio?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_J#M_4#B[3]>', INT(11), INT(36888), 'Seu velho tá praticamente verde de inveja!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.1379995346069336), FLOAT(1.2799997329711914), FLOAT(1.0999999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.990997314453125), FLOAT(-7.163000106811523), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6700000762939453), INT(15), INT(2), INT(-1)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(-0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_face", [INT(0), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(188), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(3), '<#E_6#M_6#B_0>', INT(11), INT(36889), '<C1><S5>Você não consegue ficar dois segundos sem', INT(10), 'falar asneira?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_2#B_0>', INT(11), INT(36890), '<C1>Parece que você não aprendeu nada com o que aconteceu', INT(10), 'na capital!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.359999656677246), FLOAT(1.1419997215270996), FLOAT(-10.015998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.5909996032714844), FLOAT(-151.84295654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9629998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(3), INT(107), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_6#B_0>', 'Cao, que diabos a Heiyue tá fazendo com', INT(10), 'esse perdedor?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(107), INT(3), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(3), '<#E[3]#M_2#B_0>', 'Quer dizer, ele deve dinheiro pra todo mundo, vive fugindo', INT(10), 'o tempo todo...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_2#B_0>', 'Peraí, você não tá fazendo ele trabalhar de chofer,', INT(10), 'tá?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.8480000495910645), FLOAT(1.1929998397827148), FLOAT(-9.635997772216797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.6889996528625488), FLOAT(-114.2030029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9139997959136963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(188), '<#E[G]#M_4#B_0>', 'Ah, se ele tivesse me arranjado um trampo num host club chique.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_2#M_4#B[3]>', 'Talvez eu pudesse até ter estreado como ator na', INT(10), 'Kowloon Pictures—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(2.231999397277832), FLOAT(1.1529998779296875), FLOAT(-9.73299789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.031000137329102), FLOAT(120.95700073242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7749998569488525), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(3), INT(188), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E[#70s7M]#M_2#B_0>', '<W600><S5>Cala. A. Boca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E[9]#M_2#B_0>', 'Tá bom...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.346999168395996), FLOAT(1.174999713897705), FLOAT(-10.64699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.052000045776367), FLOAT(1.0819997787475586), FLOAT(-10.004997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.25), FLOAT(1.1279997825622559), FLOAT(-10.520999908447266), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(134), '<#E_8#M_4#B_0>', '*suspiro* O cara acumulou uma dívida pesada uma década', INT(10), 'ou duas atrás. Acabou saindo de Langport por causa disso—', INT(10), 'e deixando a esposa e o filho também...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(107), INT(188), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(107), '<#E[1]#M_A#B_0>', 'Yuefa era o nome da esposa dele. E felizmente, ela era', INT(10), 'uma atriz no Teatro Oriental—o que significa que ela ganhava', INT(10), 'muito mais do que ele jamais ganhou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(107), '<#E_0#M_A#B_0>', 'Nesse sentido, talvez tenha sido melhor ele ter ido embora, não?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9079999923706055), FLOAT(1.175999641418457), FLOAT(-9.726997375488281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.776998519897461), FLOAT(-158.36895751953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7300000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(188), '<#E_E#M_4#B[3]>', 'C-Concordo plenamente, Mestre Cao!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_8#M_4#B[3]>', 'Eu não tinha mais a quem recorrer em Langport. Teria', INT(10), 'pedido ajuda à família Lu, mas eles sempre', INT(10), 'me olhavam torto quando eu aparecia...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_6#M_2#B_0><KR>', 'Seu maldito...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.2119998931884766), FLOAT(1.4379997253417969), FLOAT(-0.25999999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.6969995498657227), FLOAT(-166.208984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5809998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_A#B_0>', '...Talvez toda essa discussão seja o jeito deles de', INT(10), 'criar laços?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[4#50wG]#M_0#B_0>', 'Eu gostaria de pensar que sim. Mas não deixe o Aaron te ouvir', INT(10), 'dizendo isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.2669992446899414), FLOAT(1.4539999961853027), FLOAT(0.343999981880188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.73699951171875), FLOAT(113.99099731445312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.060999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.69999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1449999809265137), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_A#B_0>', 'Eu sei que o Leroy foi forçado a esse trabalho para pagar suas', INT(10), 'dívidas e tal, mas...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '...A razão de ele estar realmente aqui — tem algo a', INT(10), 'ver com todas aquelas pessoas da Heiyue desaparecidas,', INT(10), 'não tem?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(188), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(134), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(107), FLOAT(2.2899999618530273), FLOAT(0.9139997959136963), FLOAT(-8.993999481201172), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(188), FLOAT(2.2899999618530273), FLOAT(0.9139997959136963), FLOAT(-8.993999481201172), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(188), FLOAT(0.19999998807907104), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.1329994201660156), FLOAT(1.2749996185302734), FLOAT(1.1069998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.73699951171875), FLOAT(16.550994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1349997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2279996871948242), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_E#M[2]#B_0>', '<K><C1>...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_2#M_2#B_0>', '<KR><C1>Esse cara...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.158999443054199), FLOAT(1.1939997673034668), FLOAT(-9.785999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.422999382019043), FLOAT(126.71099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7779998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8409998416900635), INT(10), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    Command("Cmd_text_06", [INT(107), '<#E[1]#M_A#B_0><K>', 'Está correto.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.932999610900879), FLOAT(1.1929998397827148), FLOAT(-10.580997467041016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.936999797821045), FLOAT(177.3909912109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8859999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9029998779296875), FLOAT(1.191999912261963), FLOAT(-10.58199691772461), INT(20), INT(2), INT(-1)])
    CallFunction("CHR_ERASE", [INT(188)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(2.1409997940063477), FLOAT(1.240999698638916), FLOAT(1.1009998321533203), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(107), '<#E[1]#M_2#B_0>', 'Como sabem, a Heiyue tem conduzido uma', INT(10), 'investigação sobre os desaparecimentos de orientais', INT(10), 'por toda Zemuria.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(107), '<#E_2#M_2#B_0>', 'Ao fazer isso, no entanto, também encontramos informações', INT(10), 'sobre esses indivíduos mascarados e aquele dispositivo', INT(10), 'deles.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(107), INT(188), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9719996452331543), FLOAT(1.2100000381469727), FLOAT(-9.70199966430664), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.167999267578125), FLOAT(1.2699999809265137), FLOAT(-9.05099868774414), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8929996490478516), FLOAT(1.184000015258789), FLOAT(-9.673999786376953), INT(20), INT(2), INT(-1)])
    CallFunction("CHR_SHOW", [INT(188)])
    Command("Cmd_text_06", [INT(107), '<#E_0#M_2#B_0>', 'E quem encontramos bisbilhotando essa informação específica', INT(10), 'senão o próprio Leroy.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(107), '<#E[1]#M_A#B_0>', 'A princípio, suspeitei que ele estivesse sob a', INT(10), 'influência deles — ou talvez até fosse um dos vilões em', INT(10), 'questão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_E#M_2#B_0><KR>', 'O quê...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5199995040893555), FLOAT(1.4659996032714844), FLOAT(-0.7349998950958252), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.48799991607666016), FLOAT(158.04095458984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9499998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0399999618530273), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Dado o seu uso do passado, devemos presumir que', INT(10), 'você não tem mais essas suspeitas?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_6#M_0#B_0>', '...Porque ele sabe as verdadeiras identidades dos Vestígios,', INT(10), 'não sabe?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.030999183654785), FLOAT(1.1119999885559082), FLOAT(-9.18499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.031997680664062), FLOAT(-0.8789999485015869), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1939997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9869999885559082), FLOAT(1.1119999885559082), FLOAT(-9.203998565673828), INT(10), INT(0), INT(-1)])
    CallFunction("EMO_TEN", [INT(188), FLOAT(0.04999999701976776), FLOAT(-0.06999999284744263), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_face", [INT(188), '#E[9]#M_4#B_0'])
    CallFunction("chr_look_reset", [INT(188), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8269996643066406), FLOAT(1.190000057220459), FLOAT(-9.576000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.690999984741211), FLOAT(1.125), FLOAT(-9.240997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8439998626708984), FLOAT(1.190000057220459), FLOAT(-9.616996765136719), INT(10), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(188), '<#E_8#M_4#B[7]>', '...Heh. Você me pegou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E[3]#M_2#B_0>', 'É só um palpite, na real — e pra ser franco, não tem', INT(10), 'nada a ver com ninguém além de mim. Especialmente não', INT(10), 'com o Ronnie.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_2#M_2#B_0>', 'Afinal, a menos que eu possa confirmar a verdadeira identidade dele com', INT(10), 'meus próprios olhos, nunca serei capaz de encarar a Yuefa no', INT(10), 'além...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[1]#M_2#B_0><KR>', 'Você tá de brincadeira comigo...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2189998626708984), FLOAT(1.4470000267028809), FLOAT(0.12299999594688416), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.43299996852874756), FLOAT(-149.51800537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.175999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2719998359680176), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'O que isso quer dizer...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Havia outro motivo para ele ter deixado Langport? Além', INT(10), 'da dívida?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.0169992446899414), FLOAT(1.5099997520446777), FLOAT(-0.8399999141693115), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9129996299743652), FLOAT(160.52197265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9679999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.0739994049072266), FLOAT(1.5069999694824219), FLOAT(-0.8199999332427979), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E[3]#M_2#B_0>', 'Talvez isso tenha algo a ver com o homem que', INT(10), 'nos mostrou um vislumbre da verdadeira força do', INT(10), 'estilo Gekka...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0><K>', 'O máscara vermelha do vídeo, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><K>', 'Agora que paro pra pensar, acho que ele tinha a mesma', INT(10), 'cor de cabelo que o Aaron e o Leroy, não tinha?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[2]#M_2#B_0>', 'Ah...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_0#M_A#B_0>', '<C1>Haha. Quem sabe.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.601999282836914), FLOAT(1.120999813079834), FLOAT(-9.897998809814453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7269999980926514), FLOAT(115.802001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1299996376037598), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.631999969482422), FLOAT(1.121999740600586), FLOAT(-9.836997985839844), INT(10), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_face", [INT(3), '#E[#70s1]#M[#70s2+4]#B_0'])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(3), INT(-8), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(3), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.628999710083008), FLOAT(1.1459999084472656), FLOAT(-9.840999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.566999435424805), FLOAT(179.8819580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6949999332427979), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E[1]#M_2#B_0>', 'Duvido que um lixo como você tenha alguma boa', INT(10), 'intenção aqui, mas...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'Esse é um problema para a Soluções Arkride — mais do', INT(10), 'que é para você ou para a Heiyue.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(188), '#L_0#G[2]#M_2#B[3]'])
    CallFunction("chr_face", [INT(3), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(188), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.3979997634887695), FLOAT(1.11899995803833), FLOAT(-9.830997467041016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.446998596191406), FLOAT(118.4019775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9409999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0169997215270996), INT(8), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0>', 'Não que você pareça ter descoberto muita coisa,', INT(10), 'de qualquer forma — então só cala a boca e dirige,', INT(10), 'beleza?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'Até onde sei, é o mínimo que você pode fazer pra cumprir nem que seja', INT(10), 'um rege da sua obrigação com a minha mãe — sem', INT(10), 'falar da dívida financeira.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(188), INT(0), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(188), '<#L_0#G[2]#M_2#B[3]>', 'Ronnie...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_reset", [INT(188), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(188), '#E[3]#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(1.8429999351501465), FLOAT(1.1970000267028809), FLOAT(-9.64699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.1529998779296875), FLOAT(-139.63800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.995999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(188), '<#L_7#G[3]#M_4#B_0>', 'Beleza — que tal eu dirigir um pouco mais rápido, então?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#L_0#G[3]#M_4#B_0>', 'Posso até fazer umas manobras que aprendi assistindo', INT(10), 'Z1, se você quiser! Cara, as gatas piram nisso!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[6]#M_6#B_0><KR>', '<S5>Só cala a boca e segue a caminhonete,', INT(10), 'seu desgraçado!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.346999168395996), FLOAT(1.179999828338623), FLOAT(-10.75899887084961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.7929997444152832), FLOAT(127.1619873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0749998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(6), '#E_4#M_0#B_0'])
    CallFunction("chr_face", [INT(134), '#E_8#M_4#B_0'])
    Command("Cmd_text_06", [INT(107), '<#E_8#M_A#B_0>', 'Meu Deus...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(134), '<#E[9]#M_4#B_0>', 'Vejo que a fruta não cai longe do pé.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.1349992752075195), FLOAT(1.440000057220459), FLOAT(-0.6059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.552999496459961), FLOAT(-145.91796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.935999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.0979995727539062), FLOAT(1.440999984741211), FLOAT(-0.5809998512268066), INT(10), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(2), '<#E_E#M_2#B_0>', 'Tem um prédio logo à frente!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.101999282836914), FLOAT(1.4789996147155762), FLOAT(-0.2059999704360962), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.646999359130859), FLOAT(165.24200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2829999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.69999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3859996795654297), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(107), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(134), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', '<K><C1>É aquele...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Um dos locais de distribuição mais importantes da', INT(10), 'República — o Centro Logístico de Anchorville.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10387
    set_current_function("EV_03C_15_00_END")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_15_00_END

    CallFunction("SHOW_EYECATCH", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x103c0
    set_current_function("CN_15_00_01")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(3281), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0260000228881836), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(-3.7779998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.484999656677246), UNDEF(0x0), FLOAT(-142.9010009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.561999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5001', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5002', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.045999526977539), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.0970001220703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.115999221801758), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.4549999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(37500), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.003999710083008), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), FLOAT(-3.859999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3339996337890625), UNDEF(0x0), FLOAT(-147.365966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7539997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Never expected you to take on a delivery job as', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hermès this late in the game.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "It's crazy to think you're doing this when you're going", UNDEF(0x0), INT(10), UNDEF(0x0), 'into space tomorrow...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.128999710083008), UNDEF(0x0), FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(-2.0279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.160999298095703), UNDEF(0x0), FLOAT(-136.75396728515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9909999370574951), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), "Is it? I feel like I gotta get this done BECAUSE I'm", UNDEF(0x0), INT(10), UNDEF(0x0), 'going to space tomorrow.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[11110]#M_A#B[70]>', UNDEF(0x0), "I don't want to have any regrets.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0859994888305664), UNDEF(0x0), FLOAT(1.494999885559082), UNDEF(0x0), FLOAT(-3.984999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7009999752044678), UNDEF(0x0), FLOAT(-179.60595703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3529996871948242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1111110]#M_A#B_0>', UNDEF(0x0), 'Hah... Nothing ever shakes you, does it?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[112]#M_2#B[03]>', UNDEF(0x0), "So, why'd you ask me to tag along for the ride?", UNDEF(0x0), INT(10), UNDEF(0x0), 'Worried something might go south?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.088998794555664), UNDEF(0x0), FLOAT(1.375999927520752), UNDEF(0x0), FLOAT(-2.067999839782715), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8529999256134033), UNDEF(0x0), FLOAT(-178.42999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1029996871948242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[111111110]#M_2#B_0>', UNDEF(0x0), 'Yup. The job this time is a race against time—the', UNDEF(0x0), INT(10), UNDEF(0x0), 'kind of express delivery only I can pull off.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "So if my bike breaks down, it's all over.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[118]#M_A#B[7]>', UNDEF(0x0), "Obviously that's not part of the plan, but it doesn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'hurt to play it safe.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0319995880126953), UNDEF(0x0), FLOAT(1.5139999389648438), UNDEF(0x0), FLOAT(-4.038000106811523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7599992752075195), UNDEF(0x0), FLOAT(-146.4169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1479997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Does this job matter that much?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9998]#M_A#B_0>', UNDEF(0x0), 'Just what exactly are you delivering?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.218999862670898), UNDEF(0x0), FLOAT(1.4239997863769531), UNDEF(0x0), FLOAT(-1.9839997291564941), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.559999465942383), UNDEF(0x0), FLOAT(-145.61700439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8829998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[110]#M_0#B[770]>', UNDEF(0x0), "Ah, there's the distribution warehouse.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "Once we get the package from the deliveryman, we'll", UNDEF(0x0), INT(10), UNDEF(0x0), 'be racing straight to Anchorville City!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_15_00_01

    CallFunction("EVENT_BEGIN", [INT(3281)])
    CallFunction("camera_lookat", [FLOAT(3.0260000228881836), FLOAT(1.3889999389648438), FLOAT(-3.7779998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.484999656677246), FLOAT(-142.9010009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.561999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(5), INT(0)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5001', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(185), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c00', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(185), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.045999526977539), FLOAT(0.0), FLOAT(-4.0970001220703125), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(0), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.115999221801758), FLOAT(0.0), FLOAT(-2.4549999237060547), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40552), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(37500)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-10.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-7.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.0029999995604157448), FLOAT(0.0029999995604157448), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.003999710083008), FLOAT(1.3839998245239258), FLOAT(-3.859999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.3339996337890625), FLOAT(-147.365966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7539997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_A#B_0>', 'Nunca esperei que você pegasse um trabalho de entrega como', INT(10), 'Hermès a essa altura do campeonato.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(185), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_A#B_0>', 'É loucura pensar que você está fazendo isso quando vai', INT(10), 'para o espaço amanhã...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(5.128999710083008), FLOAT(1.4059996604919434), FLOAT(-2.0279998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.160999298095703), FLOAT(-136.75396728515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9909999370574951), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_0#B[7]>', 'É? Eu sinto que tenho que fazer isso EXATAMENTE PORQUE vou', INT(10), 'para o espaço amanhã.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[11110]#M_A#B[70]>', 'Não quero ter nenhum arrependimento.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(3.0859994888305664), FLOAT(1.494999885559082), FLOAT(-3.984999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7009999752044678), FLOAT(-179.60595703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3529996871948242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(65535), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[1111110]#M_A#B_0>', 'Hah... Nada te abala, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[112]#M_2#B[03]>', 'Então, por que me pediu pra vir junto no passeio?', INT(10), 'Preocupado que algo pudesse dar errado?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(5.088998794555664), FLOAT(1.375999927520752), FLOAT(-2.067999839782715), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8529999256134033), FLOAT(-178.42999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1029996871948242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(185), FLOAT(1.5)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(185), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(185), '<#E[111111110]#M_2#B_0>', 'É. O trabalho dessa vez é uma corrida contra o tempo—o', INT(10), 'tipo de entrega expressa que só eu consigo fazer.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B_0>', 'Então se minha moto quebrar, já era.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[118]#M_A#B[7]>', 'Obviamente isso não é parte do plano, mas não', INT(10), 'custa nada se prevenir.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(3.0319995880126953), FLOAT(1.5139999389648438), FLOAT(-4.038000106811523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.7599992752075195), FLOAT(-146.4169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1479997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Esse trabalho importa tanto assim?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(65535), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[9998]#M_A#B_0>', 'O que é que você tá entregando, afinal?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(5.218999862670898), FLOAT(1.4239997863769531), FLOAT(-1.9839997291564941), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.559999465942383), FLOAT(-145.61700439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8829998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[110]#M_0#B[770]>', 'Ah, lá está o armazém de distribuição.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_A#B_0>', 'Assim que pegarmos o pacote do entregador, nós', INT(10), 'vamos correr direto para a Cidade de Anchorville!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x111d0
    set_current_function("CN_15_00_01_END")
    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_15_00_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x111f4
    set_current_function("CN_15_00_03")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(3283), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.222999572753906), UNDEF(0x0), FLOAT(1.3499999046325684), UNDEF(0x0), FLOAT(-3.0959997177124023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4659996032714844), UNDEF(0x0), FLOAT(-143.20697021484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7950000762939453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5001', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5002', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.045999526977539), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.0970001220703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.115999221801758), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.4549999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(37500), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Tch, we've got less than five minutes left!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_6#M_A#B_0>', UNDEF(0x0), 'We can still make it!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[7776]#M_4#B[7]>', UNDEF(0x0), "Don't slow down! We're going straight to the station!", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.772998809814453), UNDEF(0x0), FLOAT(1.066999912261963), UNDEF(0x0), FLOAT(-3.552000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.77400016784668), UNDEF(0x0), FLOAT(1.057999610900879), UNDEF(0x0), FLOAT(-7.201999664306641), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.653999328613281), UNDEF(0x0), FLOAT(1.0409998893737793), UNDEF(0x0), FLOAT(-2.9739999771118164), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(41296), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(41495), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_15_00_03

    CallFunction("EVENT_BEGIN", [INT(3283)])
    CallFunction("camera_lookat", [FLOAT(4.222999572753906), FLOAT(1.3499999046325684), FLOAT(-3.0959997177124023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4659996032714844), FLOAT(-143.20697021484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7950000762939453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5001', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c00', INT(0)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(185), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(185), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(185), '#E_0#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.045999526977539), FLOAT(0.0), FLOAT(-4.0970001220703125), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(0), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.115999221801758), FLOAT(0.0), FLOAT(-2.4549999237060547), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40552), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("map_start_loop_move", [FLOAT(-40.0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(37500)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-10.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-7.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.0029999995604157448), FLOAT(0.0029999995604157448), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(185), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Tsc, temos menos de cinco minutos sobrando!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_6#M_A#B_0>', 'Ainda dá pra conseguir!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(-5), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[7776]#M_4#B[7]>', 'Não diminua! Vamos direto pra estação!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.772998809814453), FLOAT(1.066999912261963), FLOAT(-3.552000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(7.77400016784668), FLOAT(1.057999610900879), FLOAT(-7.201999664306641), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.653999328613281), FLOAT(1.0409998893737793), FLOAT(-2.9739999771118164), INT(4), INT(0), INT(-1)])
    CallFunction("chr_look_dir", [INT(185), INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(65535), FLOAT(0.5)])
    CallFunction("chr_face", [INT(185), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41296), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(40552), INT(30), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41495), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(40551), INT(30), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c47
    set_current_function("CN_15_00_03_END")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_15_00_03_END

    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c86
    set_current_function("QSV321_08_00")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(7628), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.358999252319336), UNDEF(0x0), FLOAT(1.9699997901916504), UNDEF(0x0), FLOAT(1.8209996223449707), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9059996604919434), UNDEF(0x0), FLOAT(64.98797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.6139984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.724998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(2.6419992446899414), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.7649998664855957), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.906000137329102), UNDEF(0x0), FLOAT(1.2139997482299805), UNDEF(0x0), FLOAT(0.27199995517730713), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.679999351501465), UNDEF(0x0), FLOAT(75.39999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.133998870849609), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.899999618530273), UNDEF(0x0), FLOAT(1.429999828338623), UNDEF(0x0), FLOAT(-0.2919999361038208), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.0), UNDEF(0x0), FLOAT(146.32000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6069998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(34636), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '...So, this pain in the butt showed up at the capital.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Yeah, before he skipped town. I figured he'd show up", UNDEF(0x0), INT(10), UNDEF(0x0), 'sooner or later...', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Heh. Looks like sooner. And something tells me this', UNDEF(0x0), INT(10), UNDEF(0x0), "ain't a coincidence.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "So, you don't know this biker guy?", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Nope. They were wearing a full-face helmet, but I', UNDEF(0x0), INT(10), UNDEF(0x0), "doubt we've ever met.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Still, if they're calling themselves a spriggan, then", UNDEF(0x0), INT(10), UNDEF(0x0), 'they at least know who I am.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Maybe it's just me, but that leather jacket certainly", UNDEF(0x0), INT(10), UNDEF(0x0), 'looks the part.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.340000152587891), UNDEF(0x0), FLOAT(1.4689998626708984), UNDEF(0x0), FLOAT(-1.6349997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5199999809265137), UNDEF(0x0), FLOAT(-128.1199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2279996871948242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "It would appear he's beaten Mr. Arkride to the punch", UNDEF(0x0), INT(10), UNDEF(0x0), 'and got into contact with Medical Director', UNDEF(0x0), INT(10), UNDEF(0x0), 'Heineman first.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Then he no doubt proposed a 4SPG—escape from', UNDEF(0x0), INT(10), UNDEF(0x0), 'Anchorville by motorbike.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "D-Doesn't it feel like he's been involved in this from", UNDEF(0x0), INT(10), UNDEF(0x0), 'the start?!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.1529998779296875), UNDEF(0x0), FLOAT(1.4169998168945312), UNDEF(0x0), FLOAT(-0.35899996757507324), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.319999694824219), UNDEF(0x0), FLOAT(162.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.496999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "It does sound like the director's actions were a little", UNDEF(0x0), INT(10), UNDEF(0x0), 'too erratic around town.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Right. Even if a warrant did go out for his arrest, it', UNDEF(0x0), INT(10), UNDEF(0x0), "wouldn't have been publicized so early in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'morning.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B[7]>', UNDEF(0x0), 'Still, he did everything and anything he could to get', UNDEF(0x0), INT(10), UNDEF(0x0), 'away from the city.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Which would suggest someone was likely hinting at', UNDEF(0x0), INT(10), UNDEF(0x0), 'trouble. Inciting him.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'E-Everything makes a lot more sense when you think', UNDEF(0x0), INT(10), UNDEF(0x0), 'about it like that!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.272998809814453), UNDEF(0x0), FLOAT(1.565000057220459), UNDEF(0x0), FLOAT(0.5529999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.919999599456787), UNDEF(0x0), FLOAT(-104.07998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8019998073577881), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B[3]>', UNDEF(0x0), "I don't think there's any doubt at this point. The only", UNDEF(0x0), INT(10), UNDEF(0x0), 'question is...why?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(34636), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B_0>', UNDEF(0x0), "He was a real jerk-off, but he wouldn't just let the", UNDEF(0x0), INT(10), UNDEF(0x0), 'medical director run away.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B_0>', UNDEF(0x0), "He definitely seems like a jerk, but surely he wouldn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'just let the medical director get away.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(41016), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Oh, hold on. Looks like I'm getting a call.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55075', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(41017), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), "Daswani's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<C1>That you, Arkride? This is Daswani.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.549999237060547), UNDEF(0x0), FLOAT(1.304999828338623), UNDEF(0x0), FLOAT(1.1380000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.159996032714844), UNDEF(0x0), FLOAT(10.759998321533203), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.495999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.606998443603516), UNDEF(0x0), FLOAT(1.3029999732971191), UNDEF(0x0), FLOAT(1.126999855041504), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(34097), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0><KR>', UNDEF(0x0), 'Miss me already, Daswani? Has there been any', UNDEF(0x0), INT(10), UNDEF(0x0), 'movement?', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0><KR>', UNDEF(0x0), "I hear you're cooperating with the guild these days.", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "<C1>Let me get straight to the point. You don't have any", UNDEF(0x0), INT(10), UNDEF(0x0), "pals in your office that I don't know about, right?", UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(1.2679996490478516), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.302000045776367), UNDEF(0x0), FLOAT(1.5069999694824219), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.559999942779541), UNDEF(0x0), FLOAT(-159.0799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2760000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.434999942779541), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[3]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0><K>', UNDEF(0x0), '<C1>Half an hour ago, some young guy came to the police', UNDEF(0x0), INT(10), UNDEF(0x0), 'station where Dr. Grant was being held.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), '<C1>He said he was a spriggan and that he had my', UNDEF(0x0), INT(10), UNDEF(0x0), 'permission to release the doctor.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E[7]#M_2#B_0><K>', UNDEF(0x0), '<C1>I guess telling the local force we were cooperating has', UNDEF(0x0), INT(10), UNDEF(0x0), 'come back to bite me.', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_08_00

    CallFunction("EVENT_BEGIN", [INT(7628)])
    CallFunction("camera_lookat", [FLOAT(4.358999252319336), FLOAT(1.9699997901916504), FLOAT(1.8209996223449707), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9059996604919434), FLOAT(64.98797607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.6139984130859375), INT(0), INT(3), INT(-1)])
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
    CallFunction("chr_create", [INT(119), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(119), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(119)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(11), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(159), FLOAT(-0.5)])
    CallFunction("chr_set_flag", [INT(10002), INT(16)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(5.724998474121094), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(2.6419992446899414), FLOAT(0.0), FLOAT(-0.7649998664855957), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(159), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(4.906000137329102), FLOAT(1.2139997482299805), FLOAT(0.27199995517730713), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.679999351501465), FLOAT(75.39999389648438), FLOAT(-0.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.133998870849609), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(5.899999618530273), FLOAT(1.429999828338623), FLOAT(-0.2919999361038208), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.0), FLOAT(146.32000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6069998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(0.0), INT(1)])
    CallFunction("flag", [INT(34636)])
    JumpWhenFalse("Loc_12", LoadResult(0))
    Command("Cmd_text_06", [INT(159), '<#E_2#M_2#B_0>', '...Então, esse pé no saco apareceu na capital.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'É, antes dele fugir da cidade. Imaginei que ele apareceria', INT(10), 'cedo ou tarde...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0><K>', 'Heh. Parece que foi cedo. E algo me diz que isso', INT(10), 'não é coincidência.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_13')

    Label("Loc_12")

    Command("Cmd_text_06", [INT(159), '<#E_2#M_2#B_0>', 'Então, você não conhece esse motoqueiro?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Não. Eles tavam usando um capacete fechado, mas', INT(10), 'duvido que a gente já tenha se encontrado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Ainda assim, se estão se chamando de spriggan, então', INT(10), 'pelo menos sabem quem eu sou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0><K>', 'Talvez seja só eu, mas aquela jaqueta de couro com certeza', INT(10), 'combina com o visual.'])
    CallFunction("wait_prompt", [])

    Label("Loc_13")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.340000152587891), FLOAT(1.4689998626708984), FLOAT(-1.6349997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5199999809265137), FLOAT(-128.1199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2279996871948242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(6), '<#E[3]#M_2#B_0>', 'Parece que ele passou a perna no Sr. Arkride', INT(10), 'e entrou em contato com o Diretor Médico', INT(10), 'Heineman primeiro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Então sem dúvida ele propôs uma 4SPG—fuga de', INT(10), 'Anchorville de moto.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(10), INT(6), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'N-Não parece que ele esteve envolvido nisso desde', INT(10), 'o começo?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.1529998779296875), FLOAT(1.4169998168945312), FLOAT(-0.35899996757507324), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.319999694824219), FLOAT(162.199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.496999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(4), INT(10), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'Realmente parece que as ações do diretor foram um pouco', INT(10), 'erráticas demais pela cidade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', 'Certo. Mesmo que um mandado de prisão tenha saído, não', INT(10), 'teria sido divulgado tão cedo de', INT(10), 'manhã.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B[7]>', 'Ainda assim, ele fez de tudo para conseguir', INT(10), 'sair da cidade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0><K>', 'O que sugere que alguém provavelmente estava avisando sobre', INT(10), 'problemas. Incitando ele.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(2), INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'T-Tudo faz muito mais sentido quando você pensa', INT(10), 'desse jeito!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.272998809814453), FLOAT(1.565000057220459), FLOAT(0.5529999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.919999599456787), FLOAT(-104.07998657226562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8019998073577881), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[32[autoE2]]#M_2#B[3]>', 'Acho que não resta dúvida agora. A única', INT(10), 'pergunta é... por quê?'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(34636)])
    JumpWhenFalse("Loc_14", LoadResult(0))
    Command("Cmd_text_06", [INT(0), '<#E[32[autoE2]]#M_2#B_0>', 'Ele era um baita babaca, mas não deixaria simplesmente o', INT(10), 'diretor médico fugir.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_15')

    Label("Loc_14")

    Command("Cmd_text_06", [INT(0), '<#E[32[autoE2]]#M_2#B_0>', 'Ele definitivamente parece um babaca, mas com certeza não', INT(10), 'deixaria o diretor médico escapar.'])
    CallFunction("wait_prompt", [])

    Label("Loc_15")

    CallFunction("sound_play_se", [INT(41016), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Ah, espera aí. Parece que tô recebendo uma ligação.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv55075'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41017), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_display_name", [INT(119), 'Voz de Daswani'])
    Command("Cmd_text_06", [INT(119), '<#E_0#M_2#B_0>', '<C1>É você, Arkride? Aqui é o Daswani.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(119), ''])
    CallFunction("camera_lookat", [FLOAT(5.549999237060547), FLOAT(1.304999828338623), FLOAT(1.1380000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.159996032714844), FLOAT(10.759998321533203), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.495999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.606998443603516), FLOAT(1.3029999732971191), FLOAT(1.126999855041504), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv55010', INT(0), INT(1), INT(1)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0), INT(1), INT(1)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(159), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.5)])
    CallFunction("EMO_PA", [INT(0), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("flag", [INT(34097)])
    JumpWhenFalse("Loc_16", LoadResult(0))
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0><KR>', 'Já sentiu minha falta, Daswani? Teve alguma', INT(10), 'movimentação?'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_17')

    Label("Loc_16")

    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0><KR>', 'Ouvi dizer que você tá cooperando com a guilda ultimamente.'])
    CallFunction("wait_prompt", [])

    Label("Loc_17")

    Command("Cmd_text_06", [INT(119), '<#E_2#M_2#B_0><K>', '<C1>Vou direto ao ponto. Você não tem nenhum', INT(10), 'amiguinho no escritório que eu não saiba, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(0), FLOAT(5.719999313354492), FLOAT(1.2679996490478516), FLOAT(1.116999626159668), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(0), FLOAT(0.04999999701976776), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(5.302000045776367), FLOAT(1.5069999694824219), FLOAT(-0.010999999940395355), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.559999942779541), FLOAT(-159.0799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2760000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.434999942779541), INT(20), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(0), '#L_7#G[3]#M[F]#B_0'])
    Command("Cmd_text_06", [INT(119), '<#L_0#G[3]#M_2#B_0><K>', '<C1>Meia hora atrás, um rapaz apareceu na delegacia', INT(10), 'onde o Dr. Grant estava detido.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(119), '<#E_2#M_2#B_0><K>', '<C1>Ele disse que era um spriggan e que tinha minha', INT(10), 'permissão pra soltar o doutor.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(119), '<#E[7]#M_2#B_0><K>', '<C1>Acho que dizer pra força local que estávamos cooperando', INT(10), 'acabou se voltando contra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13762
    set_current_function("QSV321_08_00_END")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_08_00_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()