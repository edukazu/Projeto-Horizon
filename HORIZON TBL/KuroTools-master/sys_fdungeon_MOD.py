from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "sys_fdungeon",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AreaTutorialCheck",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AvatarMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AvatarPlayer",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AvatarSelect",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BLACKJACK_START",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "BattleDemoEnd",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CARD_BATTLER_START",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(65535), INT(65535)],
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
	name= "EpsteinMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDCardGameLounge",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDCardGameLoungeCallbackFunc",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDChallengeSelect",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDHakkingSelect",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDPlayArenaVoice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDPlayPointShopVoice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDPlayShopVoice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopActivitySimulatorCallbackFunc",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopAniLoad",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopAniRelease",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopBackMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopCPHeal",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopCPHealNotEnough",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopCPSupply",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopCPSupplyEvent",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopCPSupplySurvice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopExpansitonVoice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopHealExpansion",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopIn",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopItemSupport",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopItemSupportCallbackFunc",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopItemSupportSelect",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopMain",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopMainOut",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopOut",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopRateExpansion",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopSoundSelect",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopSoundSelectCallbackFunc",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDShopWaitRandom",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FDVirtualVacationSelect",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GetShopCharaID",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GrimoireMenu",
	input_args  = [],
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
	name= "MassEffectMessage",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MassEndTutorialCheck",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MassRandDying",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MassRandHeal",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MassTutorialCheck",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MassWarp",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "POKER_START",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PlayAvatarVoice",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayBlackJack",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayCardBattler",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayChallengeBattle",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayFishing",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayPoker",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlaySoundSelectVoice",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PomMove",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ScriptHelp",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ScriptPlayLimit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ScriptTutorial",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetDefaultAvatarCharaID",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ShopTutorialCheck",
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
	name= "begin_async",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_sboost_gauge_add_value",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_pointlight_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0xa)],
	output_args = [''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_intensity",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_set",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "game_free_dungeon_mes_set",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_get_free_dungeon_avatar_chara",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_get_free_dungeon_factory_exdata",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x5), UNDEF(0x5), UNDEF(0x5)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_return_to_title",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_set_free_dungeon_avatar_chara",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "item_add",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "item_gold_get",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_gold_sub",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_sub",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_light_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "minigame_wait",
	input_args  = [],
	output_args = [],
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
	name= "portrait_hide",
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
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "shop_execute",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "shop_set_price_rate",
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
	name= "sound_set_voice_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "sound_wait_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cinema_frame",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "ui_open_cinema_frame",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_phone_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(0)],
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

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xcfd8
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
#original file addr: 0xcfea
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
#original file addr: 0xd000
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
#original file addr: 0xd016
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
#original file addr: 0xd031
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
#original file addr: 0xd047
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
#original file addr: 0xd062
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
#original file addr: 0xd08c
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
#original file addr: 0xd0a7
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
#original file addr: 0xd0c2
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
#original file addr: 0xd0ec
    set_current_function("chr_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_alpha

    Command("Cmd_characters_15", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd111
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
#original file addr: 0xd136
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
#original file addr: 0xd15b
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
#original file addr: 0xd171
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
#original file addr: 0xd18c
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
#original file addr: 0xd199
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
#original file addr: 0xd1b9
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
#original file addr: 0xd1f2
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
#original file addr: 0xd204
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
#original file addr: 0xd21f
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
#original file addr: 0xd235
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
#original file addr: 0xd242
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
#original file addr: 0xd259
    set_current_function("map_set_light_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(55), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_light_color

    Command("Cmd_map_37", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd288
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
#original file addr: 0xd2ad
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
#original file addr: 0xd2c3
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
#original file addr: 0xd2e3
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
#original file addr: 0xd335
    set_current_function("chr_set_pointlight_intensity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(52), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_intensity

    Command("Cmd_characters_34", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd35a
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
#original file addr: 0xd375
    set_current_function("chr_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(122), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_vibrate

    Command("Cmd_characters_7A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd39f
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
#original file addr: 0xd3d3
    set_current_function("EMO_PA")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd412
    set_current_function("chr_status_set")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set

    Command("Cmd_battlestatus_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd432
    set_current_function("btl_sboost_gauge_add_value")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(31), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_sboost_gauge_add_value

    Command("Cmd_btl_1F", [INT(1), LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd44e
    set_current_function("minigame_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions minigame_wait

    Command("Cmd_unknown_11_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd45b
    set_current_function("POKER_START")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions POKER_START

    Command("Cmd_unknown_11_00", [INT(1), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd47c
    set_current_function("BLACKJACK_START")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions BLACKJACK_START

    Command("Cmd_unknown_11_00", [INT(2), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd49d
    set_current_function("CARD_BATTLER_START")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CARD_BATTLER_START

    Command("Cmd_unknown_11_00", [INT(4), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd4c8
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
#original file addr: 0xd4ed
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
#original file addr: 0xd4fa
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
#original file addr: 0xd51f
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
#original file addr: 0xd53f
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
#original file addr: 0xd569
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
#original file addr: 0xd57f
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
#original file addr: 0xd591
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
#original file addr: 0xd5a3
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
#original file addr: 0xd5be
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
#original file addr: 0xd5d9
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
#original file addr: 0xd608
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
#original file addr: 0xd62d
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
#original file addr: 0xd684
    set_current_function("effect_set_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_speed

    Command("Cmd_unknown_5_1E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd6ae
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
#original file addr: 0xd6dd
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
#original file addr: 0xd6f8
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
#original file addr: 0xd72c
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
#original file addr: 0xd747
    set_current_function("item_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_add

    Command("Cmd_unknown_6_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd767
    set_current_function("item_sub")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_sub

    Command("Cmd_unknown_6_01", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd782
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
#original file addr: 0xd794
    set_current_function("item_gold_sub")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_gold_sub

    Command("Cmd_unknown_6_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd7aa
    set_current_function("item_gold_get")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

#Instructions item_gold_get

    Command("Cmd_unknown_6_08", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd7b3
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
#original file addr: 0xd7e7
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
#original file addr: 0xd7fd
    set_current_function("portrait_hide")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_hide

    Command("Cmd_portraits_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd813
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
#original file addr: 0xd838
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
#original file addr: 0xd862
    set_current_function("ui_open_cinema_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

#Instructions ui_open_cinema_frame

    Command("Cmd_ui_07", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd86b
    set_current_function("ui_close_cinema_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

#Instructions ui_close_cinema_frame

    Command("Cmd_ui_08", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd878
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
#original file addr: 0xd89d
    set_current_function("ui_open_phone_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_phone_cutin

    Command("Cmd_ui_0C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd8cc
    set_current_function("ui_close_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_close_cutin

    Command("Cmd_ui_12", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd8e7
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
#original file addr: 0xd907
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
#original file addr: 0xd914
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
#original file addr: 0xd926
    set_current_function("shop_execute")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(26), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions shop_execute

    Command("Cmd_shop_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd946
    set_current_function("shop_set_price_rate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(26), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions shop_set_price_rate

    Command("Cmd_Auto_Fix_26_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd958
    set_current_function("game_return_to_title")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions game_return_to_title

    Command("Cmd_achievements_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd965
    set_current_function("game_free_dungeon_mes_set")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_free_dungeon_mes_set

    Command("Cmd_achievements_15", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd97b
    set_current_function("game_set_free_dungeon_avatar_chara")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(45), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_set_free_dungeon_avatar_chara

    Command("Cmd_Auto_Fix_28_45", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd996
    set_current_function("game_get_free_dungeon_avatar_chara")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(46), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_get_free_dungeon_avatar_chara

    Command("Cmd_Auto_Fix_28_46", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd9a8
    set_current_function("game_get_free_dungeon_factory_exdata")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(49), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_get_free_dungeon_factory_exdata

    Command("Cmd_Auto_Fix_28_49", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd9d2
    set_current_function("HELP_SHOW")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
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
#original file addr: 0xdd13
    set_current_function("FDShopAniLoad")
#Instructions FDShopAniLoad

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xdd1c
    set_current_function("FDShopAniRelease")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(34354), UNDEF(0x0)],
    )

#Instructions FDShopAniRelease

    CallFunction("reset_flag", [INT(34354)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xdd3a
    set_current_function("FDShopMain")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34354), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34354), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(34354), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35230), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35231), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.9499998092651367), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.369999885559082), UNDEF(0x0), FLOAT(0.8799998760223389), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(34354), UNDEF(0x0)],
    )

#Instructions FDShopMain

    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("rand", [INT(1), INT(100)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(901))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(26013))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(26014))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", 'AniEvTemune')
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("flag", [INT(34354)])
    JumpWhenFalse("Loc_10", LoadResult(0))
    AssignVar("VAR_7", INT(26014))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26015))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_10")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    AssignVar("VAR_7", INT(902))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26070))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26071))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEvTemune')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("flag", [INT(34354)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    AssignVar("VAR_7", INT(26071))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26072))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_11")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_12", LoadResult(0))
    AssignVar("VAR_7", INT(900))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26290))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26291))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEv90000')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("flag", [INT(34354)])
    JumpWhenFalse("Loc_12", LoadResult(0))
    AssignVar("VAR_7", INT(26291))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26292))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_12")

    JumpWhenFalse("Loc_13", greateroreq(LoadVar("VAR_1"), INT(50)))
    AssignVar("VAR_7", 'AniEvTeburi')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_13", LoadResult(0))
    AssignVar("VAR_7", 'AniEv90015')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")

    Label("Loc_13")

    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEvWait'])
    CallFunction("flag", [INT(35230)])
    AssignVar("VAR_7", LoadResult(0))
    CallFunction("flag", [INT(35231)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_7"), isfalse(LoadResult(0))))
    AssignVar("VAR_7", INT(26013))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    AssignVar("VAR_7", 'AniEvTemune')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_15')

    Label("Loc_14")

    Command("Cmd_sound_22", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])

    Label("Loc_15")

    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), LoadVar("VAR_5")])
    CallFunction("chr_face", [LoadVar("VAR_2"), LoadVar("VAR_6")])
    CallFunction("map_set_light_color", [FLOAT(0.04999999701976776), FLOAT(0.09999999403953552), FLOAT(0.2999999523162842), FLOAT(0.0), INT(1), LoadVar("PARAM_0")])
    CallFunction("chr_set_pointlight_enable", [LoadVar("VAR_2"), INT(1), ''])
    CallFunction("chr_set_pointlight_param", [LoadVar("VAR_2"), FLOAT(-0.9499998092651367), FLOAT(1.299999713897705), FLOAT(0.5), FLOAT(1.369999885559082), FLOAT(0.8799998760223389), FLOAT(0.6499998569488525), FLOAT(3.5), FLOAT(1.299999713897705), FLOAT(4.0), FLOAT(1.0), FLOAT(1.0), FLOAT(100.0)])
    CallFunction("chr_set_pointlight_intensity", [LoadVar("VAR_2"), FLOAT(2.0), FLOAT(0.5), INT(3)])
    CallFunction("set_flag", [INT(34354)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe10c
    set_current_function("FDShopMainOut")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

#Instructions FDShopMainOut

    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("rand", [INT(1), INT(100)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(901))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(26034))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", 'AniEvRei')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(64))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_16", or2(greateroreq(LoadVar("VAR_1"), INT(35)), lowerthan(LoadVar("VAR_1"), INT(67))))
    AssignVar("VAR_7", INT(26035))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    JUMP('Loc_17')

    Label("Loc_16")

    JumpWhenFalse("Loc_17", greateroreq(LoadVar("VAR_1"), INT(67)))
    AssignVar("VAR_7", INT(26036))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(modulo(LoadVar("VAR_1"), INT(2)), INT(1)))
    AssignVar("VAR_7", 'AniEvYaa')
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_18")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_19", LoadResult(0))
    AssignVar("VAR_7", INT(902))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26090))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", 'AniEv90020')
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JumpWhenFalse("Loc_20", or2(greateroreq(LoadVar("VAR_1"), INT(35)), lowerthan(LoadVar("VAR_1"), INT(67))))
    AssignVar("VAR_7", INT(26091))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    JUMP('Loc_21')

    Label("Loc_20")

    JumpWhenFalse("Loc_21", greateroreq(LoadVar("VAR_1"), INT(67)))
    AssignVar("VAR_7", INT(26092))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")

    Label("Loc_21")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_3"), INT(26092)))
    AssignVar("VAR_7", 'AniEvShopGyu')
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")

    Label("Loc_19")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_22", LoadResult(0))
    AssignVar("VAR_7", INT(900))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26305))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", 'AniEv90020')
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_23", greateroreq(LoadVar("VAR_1"), INT(50)))
    AssignVar("VAR_7", INT(26306))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")

    Label("Loc_23")

    JumpWhenFalse("Loc_22", equal(modulo(LoadVar("VAR_1"), INT(2)), INT(1)))
    AssignVar("VAR_7", 'AniEv90025')
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_22")

    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), LoadVar("VAR_4"), FLOAT(0.19999998807907104), FLOAT(1.0), LoadVar("VAR_6")])
    CallFunction("chr_face", [LoadVar("VAR_2"), LoadVar("VAR_5")])
    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("chr_set_pointlight_intensity", [LoadVar("VAR_2"), FLOAT(0.0), FLOAT(1.1999998092651367), INT(3)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe3e9
    set_current_function("FDShopIn")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36575), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDShopIn

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26025))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26026))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", 'AniEv90001')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_24", LoadResult(0))
    AssignVar("VAR_5", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(26081))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26082))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90001')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_24")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_25", LoadResult(0))
    AssignVar("VAR_5", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(26298))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26299))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90001')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_25")

    CallFunction("flag", [INT(36575)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("flag", [INT(36576)])
    JumpWhenFalse("Loc_26", or2(TopVar("VAR_5"), isfalse(LoadResult(0))))
    CallFunction("sound_play_voice", [LoadVar("VAR_0"), LoadVar("VAR_1"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_27')

    Label("Loc_26")

    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])

    Label("Loc_27")

    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), LoadVar("VAR_3")])
    CallFunction("chr_face", [LoadVar("VAR_0"), LoadVar("VAR_4")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0xe5a4
    set_current_function("FDShopOut")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDShopOut

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26027))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26028))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", 'AniEv90001End')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_28", LoadResult(0))
    AssignVar("VAR_5", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(26083))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26084))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90001End')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_28")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_29", LoadResult(0))
    AssignVar("VAR_5", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(26300))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26301))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90001End')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_29")

    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), LoadVar("VAR_3")])
    CallFunction("chr_face", [LoadVar("VAR_0"), LoadVar("VAR_4")])
    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0xe6ee
    set_current_function("FDShopCPHeal")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDShopCPHeal

    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("rand", [INT(1), INT(100)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(901))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(26029))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(26029))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", 'AniEvShopTewatasi')
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_30", LoadVar("PARAM_0"))
    AssignVar("VAR_7", INT(26030))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26031))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEvShopRyoteMae')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")

    Label("Loc_30")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_31", LoadResult(0))
    AssignVar("VAR_7", INT(902))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26085))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26085))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEvShopTewatasi')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_31", LoadVar("PARAM_0"))
    AssignVar("VAR_7", INT(26086))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26087))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEvShopTeukase')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")

    Label("Loc_31")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_32", LoadResult(0))
    AssignVar("VAR_7", INT(900))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", INT(26302))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26302))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", 'AniEv90035')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_32", LoadVar("PARAM_0"))
    AssignVar("VAR_7", INT(26303))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", INT(26303))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")

    Label("Loc_32")

    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), LoadVar("VAR_5")])
    CallFunction("chr_face", [LoadVar("VAR_2"), LoadVar("VAR_6")])
    Command("Cmd_sound_22", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe8d6
    set_current_function("FDShopCPHealNotEnough")
#Instructions FDShopCPHealNotEnough

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe8df
    set_current_function("FDShopWaitRandom")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDShopWaitRandom

    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("rand", [INT(0), INT(90)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(901))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26016))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", 'AniEvShopSian')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_33", or2(greateroreq(LoadVar("VAR_0"), INT(30)), lowerthan(LoadVar("VAR_0"), INT(60))))
    AssignVar("VAR_5", INT(26017))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90045')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_34')

    Label("Loc_33")

    JumpWhenFalse("Loc_34", greateroreq(LoadVar("VAR_0"), INT(60)))
    AssignVar("VAR_5", INT(26018))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90050')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_34")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_35", LoadResult(0))
    AssignVar("VAR_5", INT(902))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26073))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEvShopTekosi')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_35", greateroreq(LoadVar("VAR_0"), INT(45)))
    AssignVar("VAR_5", INT(26074))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90060')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_35")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_36", LoadResult(0))
    AssignVar("VAR_5", INT(900))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(26293))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEvShopSian')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_36", greateroreq(LoadVar("VAR_0"), INT(45)))
    AssignVar("VAR_5", INT(26294))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'AniEv90030')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_36")

    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), LoadVar("VAR_3")])
    CallFunction("chr_face", [LoadVar("VAR_1"), LoadVar("VAR_4")])
    CallFunction("sound_play_voice", [LoadVar("VAR_1"), LoadVar("VAR_2"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0xeb05
    set_current_function("FDPlayShopVoice")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDPlayShopVoice

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26019))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26020))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_37", LoadResult(0))
    AssignVar("VAR_4", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26075))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26076))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_37")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_38", LoadResult(0))
    AssignVar("VAR_4", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26295))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26295))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_38")

    CallFunction("chr_face", [LoadVar("VAR_0"), LoadVar("VAR_3")])
    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xec12
    set_current_function("FDPlayPointShopVoice")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDPlayPointShopVoice

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26021))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26022))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_39", LoadResult(0))
    AssignVar("VAR_4", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26077))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26078))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_39")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_40", LoadResult(0))
    AssignVar("VAR_4", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26296))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26296))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_40")

    CallFunction("chr_face", [LoadVar("VAR_0"), LoadVar("VAR_3")])
    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xed1f
    set_current_function("FDPlayArenaVoice")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDPlayArenaVoice

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26023))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26024))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '#M[#1c[autoM0]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_41", LoadResult(0))
    AssignVar("VAR_4", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26079))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26080))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_41")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_42", LoadResult(0))
    AssignVar("VAR_4", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26297))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26297))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '#M[#1c[autoM4]]')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_42")

    CallFunction("chr_face", [LoadVar("VAR_0"), LoadVar("VAR_3")])
    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xee2c
    set_current_function("FDShopBackMenu")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return to Previous Menu', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36575), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(622), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Leave', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions FDShopBackMenu

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Voltar ao Menu Anterior', INT(0)])
    CallFunction("flag", [INT(36575)])
    AssignVar("VAR_1", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(622)])
    JumpWhenFalse("Loc_43", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("menu_additem", [INT(0), 'Sair', INT(1)])

    Label("Loc_43")

    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_44", LoadResult(0))
    AssignVar("VAR_1", INT(2))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_44")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xefe9
    set_current_function("FDShopCPSupplySurvice")
#Instructions FDShopCPSupplySurvice

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeff2
    set_current_function("FDShopCPSupply")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(630), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65531), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopCPSupply

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(1000))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_52")

    JumpWhenFalse("Loc_45", nonequal(LoadVar("VAR_1"), INT(1)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("game_free_dungeon_mes_set", [INT(5)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Pegar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_1")])
    CallFunction("menu_open", [INT(0), INT(-1), INT(630), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_46")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_3", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_47", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_48", equal(LoadResult(0), INT(1)))
    JUMP('Loc_49')

    Label("Loc_47")

    CallFunction("item_gold_get", [])
    JumpWhenFalse("Loc_50", greateroreq(LoadResult(0), LoadVar("VAR_2")))
    CallFunction("item_gold_sub", [LoadVar("VAR_2")])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("game_free_dungeon_mes_set", [INT(6)])
    CallFunction("FDShopCPHeal", [INT(0)])
    CallFunction("sound_play_se", [INT(40421), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_status_set", [INT(65531), INT(4), INT(0)])
    CallFunction("btl_sboost_gauge_add_value", [INT(400)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    JUMP('Loc_51')

    Label("Loc_50")

    CallFunction("FDShopCPHealNotEnough", [])
    CallFunction("game_free_dungeon_mes_set", [INT(7)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])

    Label("Loc_51")

    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_49')

    Label("Loc_48")

    JUMP('Loc_49')

    Label("Loc_49")

    JUMP('Loc_52')

    Label("Loc_45")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_1"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf34e
    set_current_function("FDShopCPSupplyEvent")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Take a thermae bath in the Holy Spirit Spring?', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Pay ', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' mira to bathe in the Holy Spirit Spring?', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Bathe', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(630), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40349), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopCPSupplyEvent

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_64")

    JumpWhenFalse("Loc_53", nonequal(LoadVar("VAR_1"), INT(1)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("global_work", [INT(29)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(500))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(450))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(10))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(1))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("game_get_free_dungeon_factory_exdata", [LoadVar("VAR_6"), LoadVar("VAR_2"), LoadInt(-32), LoadInt(-24), LoadInt(-16)])
    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_3"), INT(0)))
    Command("Cmd_text_08", [INT(65535), '<C1>Tomar um banho termal na Fonte do Espírito Santo?', INT(16), INT(22), INT(8)])
    JUMP('Loc_55')

    Label("Loc_54")

    Command("Cmd_text_08", [INT(65535), '<C1>Pagar', INT(23), LoadVar("VAR_3"), '  mira para se banhar na Fonte do Espírito Santo?', INT(16), INT(22), INT(8)])

    Label("Loc_55")

    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Tomar Banho', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_1")])
    CallFunction("menu_open", [INT(0), INT(-1), INT(630), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_7")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    AssignVar("VAR_7", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_7")

    Label("Loc_56")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_7", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_57", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_58", equal(LoadResult(0), INT(1)))
    JUMP('Loc_59')

    Label("Loc_57")

    CallFunction("item_gold_get", [])
    JumpWhenFalse("Loc_60", greateroreq(LoadResult(0), LoadVar("VAR_3")))
    CallFunction("item_gold_sub", [LoadVar("VAR_3")])
    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_3"), INT(0)))
    JUMP('Loc_62')

    Label("Loc_61")

    CallFunction("sound_play_se", [INT(40349), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])

    Label("Loc_62")

    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(-60.0), INT(1)])
    AssignVar("VAR_7", INT(6303))
    SAVERESULT(0)
    Return()
    JUMP('Loc_63')

    Label("Loc_60")

    CallFunction("FDShopCPHealNotEnough", [])
    CallFunction("game_free_dungeon_mes_set", [INT(7)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])

    Label("Loc_63")

    AssignVar("VAR_7", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_7")
    JUMP('Loc_59')

    Label("Loc_58")

    JUMP('Loc_59')

    Label("Loc_59")

    POP(20)
    JUMP('Loc_64')

    Label("Loc_53")

    AssignVar("VAR_2", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf731
    set_current_function("FDShopRateExpansion")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Cannot raise the shop discount rate any further.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1007), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Insufficient Workshop Points.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Use Workshop Points to raise the Epstein Workshop's discount rate to <C2>", UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<C1>%?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Workshop Points: <C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1), '<C1> WP<I165><C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), '<C1> WP', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Yes', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'No', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopRateExpansion

    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("global_work", [INT(30)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Não dá pra aumentar mais o desconto da loja.', INT(16), INT(22), INT(8)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_65")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(50))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("game_get_free_dungeon_factory_exdata", [LoadVar("VAR_4"), LoadVar("VAR_0"), LoadInt(-32), LoadInt(-24), LoadInt(-16)])
    AssignVar("VAR_5", LoadVar("VAR_3"))
    CallFunction("item_count_get", [INT(107)])
    JumpWhenFalse("Loc_66", greaterthan(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("sound_play_se", [INT(1007), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Pontos de Oficina insuficientes.', INT(16), INT(22), INT(8)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()

    Label("Loc_66")

    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    AssignVar("VAR_5", INT(8))
    AssignVar("VAR_6", INT(22))
    AssignVar("VAR_7", INT(16))
    AssignVar("VAR_8", '<C1> WP')
    CallFunction("item_count_get", [INT(107)])
    AssignVar("VAR_9", subtract(LoadResult(0), LoadVar("VAR_3")))
    AssignVar("VAR_10", INT(23))
    AssignVar("VAR_11", '<C1> WP<I165><C2>')
    CallFunction("item_count_get", [INT(107)])
    Command("Cmd_text_08", [TopVar("VAR_6"),TopVar("VAR_7"),TopVar("VAR_8"),TopVar("VAR_9"),TopVar("VAR_10"),TopVar("VAR_11"),TopVar("VAR_12"), INT(65535), '<C1>Usar Pontos de Oficina para aumentar o desconto na Oficina Epstein para <C2>', INT(23), LoadVar("VAR_2"), '<C1>%?', INT(10), 'Pontos de Oficina: <C2>', INT(23), LoadResult(0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Sim', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Não', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_67")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_6", LoadVar("VAR_5"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_68", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_69", equal(LoadResult(0), INT(1)))
    JUMP('Loc_70')

    Label("Loc_68")

    CallFunction("sound_play_se", [INT(40421), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("item_sub", [INT(107), LoadVar("VAR_3")])
    CallFunction("set_global_work", [INT(30), add(LoadVar("VAR_0"), INT(1))])
    CallFunction("FDShopExpansitonVoice", [])
    JUMP('Loc_70')

    Label("Loc_69")

    JUMP('Loc_70')

    Label("Loc_70")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0xfb84
    set_current_function("FDShopHealExpansion")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Cannot lower the price of a Holy Spirit Spring visit', UNDEF(0x0), INT(10), UNDEF(0x0), 'any further.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1007), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Insufficient Workshop Points.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Use Workshop Points to lower the cost of bathing in the Holy Spirit Spring to <C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<C1> mira?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Workshop Points: <C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1), ' <C1>WP<I165><C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), ' <C1>WP', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Yes', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'No', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopHealExpansion

    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("global_work", [INT(29)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Não dá pra baixar mais o preço da visita à Fonte do', INT(10), 'Espírito Santo.', INT(16), INT(22), INT(8)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_71")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(1000))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(800))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(50))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("game_get_free_dungeon_factory_exdata", [LoadVar("VAR_4"), LoadVar("VAR_0"), LoadInt(-32), LoadInt(-24), LoadInt(-16)])
    AssignVar("VAR_5", LoadVar("VAR_3"))
    CallFunction("item_count_get", [INT(107)])
    JumpWhenFalse("Loc_72", greaterthan(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("sound_play_se", [INT(1007), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Pontos de Oficina insuficientes.', INT(16), INT(22), INT(8)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()

    Label("Loc_72")

    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    AssignVar("VAR_5", INT(8))
    AssignVar("VAR_6", INT(22))
    AssignVar("VAR_7", INT(16))
    AssignVar("VAR_8", ' <C1>WP')
    CallFunction("item_count_get", [INT(107)])
    AssignVar("VAR_9", subtract(LoadResult(0), LoadVar("VAR_3")))
    AssignVar("VAR_10", INT(23))
    AssignVar("VAR_11", ' <C1>WP<I165><C2>')
    CallFunction("item_count_get", [INT(107)])
    Command("Cmd_text_08", [TopVar("VAR_6"),TopVar("VAR_7"),TopVar("VAR_8"),TopVar("VAR_9"),TopVar("VAR_10"),TopVar("VAR_11"),TopVar("VAR_12"), INT(65535), '<C1>Usar Pontos de Oficina para baixar o custo do banho na Fonte do Espírito Santo para <C2>', INT(23), LoadVar("VAR_2"), '<C1> mira?', INT(10), 'Pontos de Oficina: <C2>', INT(23), LoadResult(0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Sim', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Não', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_73", LoadResult(0))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_73")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_6", LoadVar("VAR_5"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_74", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_75", equal(LoadResult(0), INT(1)))
    JUMP('Loc_76')

    Label("Loc_74")

    CallFunction("sound_play_se", [INT(40421), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("item_sub", [INT(107), LoadVar("VAR_3")])
    CallFunction("set_global_work", [INT(29), add(LoadVar("VAR_0"), INT(1))])
    CallFunction("FDShopExpansitonVoice", [])
    JUMP('Loc_76')

    Label("Loc_75")

    JUMP('Loc_76')

    Label("Loc_76")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0xffe3
    set_current_function("FDShopExpansitonVoice")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDShopExpansitonVoice

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(26032))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(26033))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_77", LoadResult(0))
    AssignVar("VAR_4", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26088))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26089))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_77")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_78", LoadResult(0))
    AssignVar("VAR_4", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(26304))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(26304))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", '')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_78")

    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), LoadVar("VAR_3")])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#M[#1c[autoM4]]'])
    Command("Cmd_sound_22", [LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0x10107
    set_current_function("FDShopItemSupport")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.ShopFlagCheck', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Orbment Settings', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Buy Equipment/Customize', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Buy Items/Trade', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '<C3>Repair Fragments', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '<C3>Exchange Marduk Points', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36711), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '<C2>Forge Onyx Steel/Enhance Equipment', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36711), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(950), UNDEF(0x0), INT(174), UNDEF(0x0), INT(1), UNDEF(0x0), 'sys_fdungeon.FDShopItemSupportCallbackFunc', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(950), UNDEF(0x0), INT(225), UNDEF(0x0), INT(1), UNDEF(0x0), 'sys_fdungeon.FDShopItemSupportCallbackFunc', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(310), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(311), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(312), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(327), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheck', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheckOver', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheckOff', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(315), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(303), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(316), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopItemSupport

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunctionFromAnotherScript("system", "ShopFlagCheck", [])

    Label("Loc_92")

    JumpWhenFalse("Loc_79", nonequal(LoadVar("VAR_0"), INT(6)))
    CallFunction("menu_create", [INT(0), INT(4), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Configurações de Orbment', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Comprar Equipamento/Customizar', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Comprar Itens/Trocar', INT(2)])
    CallFunction("menu_additem", [INT(0), '<C3>Reparar Fragmentos', INT(3)])
    CallFunction("menu_additem", [INT(0), '<C3>Trocar Pontos Marduk', INT(4)])
    CallFunction("flag", [INT(36711)])
    JumpWhenFalse("Loc_80", LoadResult(0))
    CallFunction("menu_additem", [INT(0), '<C2>Forjar Aço de Ônix/Melhorar Equipamento', INT(5)])

    Label("Loc_80")

    CallFunction("menu_additem", [INT(0), 'Voltar', INT(6)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_0")])
    CallFunction("flag", [INT(36711)])
    JumpWhenFalse("Loc_81", LoadResult(0))
    CallFunction("menu_open", [INT(0), INT(950), INT(174), INT(1), 'sys_fdungeon.FDShopItemSupportCallbackFunc'])
    JUMP('Loc_82')

    Label("Loc_81")

    CallFunction("menu_open", [INT(0), INT(950), INT(225), INT(1), 'sys_fdungeon.FDShopItemSupportCallbackFunc'])

    Label("Loc_82")

    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_83", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_83")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_84", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_85", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_86", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_87", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_88", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_89", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_90", equal(LoadResult(0), INT(6)))
    JUMP('Loc_91')

    Label("Loc_84")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(310), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_85")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(311), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_86")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(312), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_87")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(327), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_88")

    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheck", [])
    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheckOver", [])
    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheckOff", [])
    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(315), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_89")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(303), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_90")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(316), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_91')

    Label("Loc_91")

    JUMP('Loc_92')

    Label("Loc_79")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x106ae
    set_current_function("FDShopItemSupportSelect")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(310), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(311), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(312), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(327), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheck', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheckOver', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.SetMKItemFlagCheckOff', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(315), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(303), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(316), UNDEF(0x0), INT(241), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopItemSupportSelect

    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("global_work", [INT(30)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(10))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("game_get_free_dungeon_factory_exdata", [LoadVar("VAR_5"), LoadVar("VAR_1"), LoadInt(-32), LoadInt(-24), LoadInt(-16)])
    AssignVar("VAR_6", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_93", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_94", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_95", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_96", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_97", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_98", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_99", equal(LoadResult(0), INT(6)))
    JUMP('Loc_100')

    Label("Loc_93")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(310), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_94")

    CallFunction("shop_set_price_rate", [divide(subtract(FLOAT(100.0), LoadVar("VAR_2")), FLOAT(100.0))])
    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(311), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_95")

    CallFunction("shop_set_price_rate", [divide(subtract(FLOAT(100.0), LoadVar("VAR_2")), FLOAT(100.0))])
    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(312), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_96")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(327), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_97")

    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheck", [])
    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheckOver", [])
    CallFunctionFromAnotherScript("system2", "SetMKItemFlagCheckOff", [])
    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(315), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_98")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(303), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_99")

    CallFunction("FDShopIn", [])
    CallFunction("shop_execute", [INT(316), INT(241), INT(1)])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    CallFunction("FDShopOut", [])
    JUMP('Loc_100')

    Label("Loc_100")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10abf
    set_current_function("FDShopItemSupportCallbackFunc")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(768), UNDEF(0x0), INT(1126), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Synthesize sepith into quartz, purchase arts plugins,', UNDEF(0x0), INT(10), UNDEF(0x0), 'and open orbment slots.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Purchase equipment and customize weapons.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Purchase and trade for items.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Repair data in order to obtain unique rewards.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Exchange items for Marduk Points or vice versa.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Craft a unique weapon using Onyx Steel.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Return to the Support Menu', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

#Instructions FDShopItemSupportCallbackFunc

    CallFunction("mes_coordinate", [INT(-1), INT(768), INT(1126), INT(138)])
    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_101", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_102", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_103", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_104", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_105", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_106", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_107", equal(LoadResult(0), INT(6)))
    JUMP('Loc_108')

    Label("Loc_101")

    Command("Cmd_text_08", [INT(65535), 'Sintetizar sepith em quartzo, comprar plugins de arts', INT(10), 'e abrir slots de orbal.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_102")

    Command("Cmd_text_08", [INT(65535), 'Comprar equipamento e customizar armas.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_103")

    Command("Cmd_text_08", [INT(65535), 'Comprar e trocar itens.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_104")

    Command("Cmd_text_08", [INT(65535), 'Reparar dados para obter recompensas únicas.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_105")

    Command("Cmd_text_08", [INT(65535), 'Trocar itens por Pontos Marduk ou vice-versa.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_106")

    Command("Cmd_text_08", [INT(65535), 'Criar uma arma única usando Aço de Ônix.', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_107")

    Command("Cmd_text_08", [INT(65535), 'Voltar ao Menu de Suporte', INT(16), INT(22)])
    JUMP('Loc_108')

    Label("Loc_108")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10c60
    set_current_function("FDShopActivitySimulatorCallbackFunc")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(768), UNDEF(0x0), INT(1126), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Play a four-player round of the card game 'Seven", UNDEF(0x0), INT(10), UNDEF(0x0), "Hearts' with your party members.", UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Challenge trial stages to test Mare's hacking abilities.", UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Drive or race a vehicle on a virtual race course.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Experience various activities within virtual reality.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Return to the Support Menu', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

#Instructions FDShopActivitySimulatorCallbackFunc

    CallFunction("mes_coordinate", [INT(-1), INT(768), INT(1126), INT(138)])
    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_109", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_110", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_111", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_112", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_113", equal(LoadResult(0), INT(4)))
    JUMP('Loc_114')

    Label("Loc_109")

    Command("Cmd_text_08", [INT(65535), 'Jogar uma partida de 4 jogadores do jogo de cartas', INT(10), "'Seven Hearts' com seu grupo.", INT(16), INT(22)])
    JUMP('Loc_114')

    Label("Loc_110")

    Command("Cmd_text_08", [INT(65535), 'Desafiar estágios de teste para provar as habilidades de hacking da Mare.', INT(16), INT(22)])
    JUMP('Loc_114')

    Label("Loc_111")

    Command("Cmd_text_08", [INT(65535), 'Dirigir ou correr com um veículo numa pista virtual.', INT(16), INT(22)])
    JUMP('Loc_114')

    Label("Loc_112")

    Command("Cmd_text_08", [INT(65535), 'Experimentar várias atividades na realidade virtual.', INT(16), INT(22)])
    JUMP('Loc_114')

    Label("Loc_113")

    Command("Cmd_text_08", [INT(65535), 'Voltar ao Menu de Suporte', INT(16), INT(22)])
    JUMP('Loc_114')

    Label("Loc_114")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10d9f
    set_current_function("FDChallengeSelect")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36595), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36596), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6070), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36506), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6072), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36633), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36507), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6074), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36634), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36508), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6076), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36635), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6078), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36637), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36510), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6080), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36638), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(33568), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36595), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(6082), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36640), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(950), UNDEF(0x0), INT(405), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions FDChallengeSelect

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_142")

    JumpWhenFalse("Loc_115", nonequal(LoadVar("VAR_0"), INT(7)))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", '<I438>Challenge 1 - Kruga Warriors & Eisenschild')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '<I438>Challenge 2 - Five Creepy Sheep')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '<I438>Challenge 3 - Adamantis e+')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", '<I438>Challenge 4 - Dishonest Ladies')
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", '<I438>Challenge 5 - Dithering Kong')
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", '<I438>Challenge 6 - Grendel Shin')
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", '<I438>Challenge 7 - The Dark Transcendents')
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_116", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 1 - Kruga Warriors & Eisenschild')
    SetVarToAnotherVarValue("VAR_2", input="VAR_9")

    Label("Loc_116")

    CallFunction("flag", [INT(36591)])
    JumpWhenFalse("Loc_117", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 2 - Five Creepy Sheep')
    SetVarToAnotherVarValue("VAR_3", input="VAR_9")

    Label("Loc_117")

    CallFunction("flag", [INT(36592)])
    JumpWhenFalse("Loc_118", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 3 - Adamantis e+')
    SetVarToAnotherVarValue("VAR_4", input="VAR_9")

    Label("Loc_118")

    CallFunction("flag", [INT(36593)])
    JumpWhenFalse("Loc_119", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 4 - Dishonest Ladies')
    SetVarToAnotherVarValue("VAR_5", input="VAR_9")

    Label("Loc_119")

    CallFunction("flag", [INT(36594)])
    JumpWhenFalse("Loc_120", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 5 - Dithering Kong')
    SetVarToAnotherVarValue("VAR_6", input="VAR_9")

    Label("Loc_120")

    CallFunction("flag", [INT(36595)])
    JumpWhenFalse("Loc_121", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 6 - Grendel Shin')
    SetVarToAnotherVarValue("VAR_7", input="VAR_9")

    Label("Loc_121")

    CallFunction("flag", [INT(36596)])
    JumpWhenFalse("Loc_122", LoadResult(0))
    AssignVar("VAR_9", '<I439>Challenge 7 - The Dark Transcendents')
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")

    Label("Loc_122")

    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_2"), INT(6070)])
    CallFunction("flag", [INT(36506)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_123", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_3"), INT(6072)])
    CallFunction("set_flag", [INT(36633)])

    Label("Loc_123")

    CallFunction("flag", [INT(36507)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_124", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_4"), INT(6074)])
    CallFunction("set_flag", [INT(36634)])

    Label("Loc_124")

    CallFunction("flag", [INT(36508)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_125", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_5"), INT(6076)])
    CallFunction("set_flag", [INT(36635)])

    Label("Loc_125")

    CallFunction("flag", [INT(36509)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_126", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_6"), INT(6078)])
    CallFunction("set_flag", [INT(36637)])

    Label("Loc_126")

    CallFunction("flag", [INT(36510)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_127", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_7"), INT(6080)])
    CallFunction("set_flag", [INT(36638)])

    Label("Loc_127")

    CallFunction("flag", [INT(33568)])
    AssignVar("VAR_9", LoadResult(0))
    CallFunction("flag", [INT(36595)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_9", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_128", or2(TopVar("VAR_9"), LoadResult(0)))
    CallFunction("menu_additem", [INT(0), LoadVar("VAR_8"), INT(6082)])
    CallFunction("set_flag", [INT(36640)])

    Label("Loc_128")

    CallFunction("menu_additem", [INT(0), 'Voltar', INT(7)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_1")])
    CallFunction("menu_open", [INT(0), INT(950), INT(405), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_9")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_129", LoadResult(0))
    AssignVar("VAR_9", INT(7))
    SetVarToAnotherVarValue("VAR_0", input="VAR_9")

    Label("Loc_129")

    AssignVar("VAR_9", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_130", equal(LoadResult(0), INT(6070)))
    JumpWhenTrue("Loc_131", equal(LoadResult(0), INT(6072)))
    JumpWhenTrue("Loc_132", equal(LoadResult(0), INT(6074)))
    JumpWhenTrue("Loc_133", equal(LoadResult(0), INT(6076)))
    JumpWhenTrue("Loc_134", equal(LoadResult(0), INT(6078)))
    JumpWhenTrue("Loc_135", equal(LoadResult(0), INT(6080)))
    JumpWhenTrue("Loc_136", equal(LoadResult(0), INT(6082)))
    JUMP('Loc_137')

    Label("Loc_130")

    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_131")

    AssignVar("VAR_9", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_132")

    AssignVar("VAR_9", INT(2))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_133")

    AssignVar("VAR_9", INT(3))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_134")

    AssignVar("VAR_9", INT(4))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_135")

    AssignVar("VAR_9", INT(5))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_136")

    AssignVar("VAR_9", INT(6))
    SetVarToAnotherVarValue("VAR_1", input="VAR_9")
    JUMP('Loc_137')

    Label("Loc_137")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_9", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_138", equal(LoadResult(0), INT(7)))
    JUMP('Loc_139')

    Label("Loc_138")

    AssignVar("VAR_9", INT(-1))
    SAVERESULT(0)
    POP(36)
    Return()
    JUMP('Loc_140')

    Label("Loc_139")

    CallFunction("PlayChallengeBattle", [LoadVar("VAR_0")])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_9")
    JumpWhenFalse("Loc_141", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_9", LoadVar("VAR_0"))
    SAVERESULT(0)
    POP(36)
    Return()

    Label("Loc_141")

    JUMP('Loc_140')

    Label("Loc_140")

    POP(28)
    JUMP('Loc_142')

    Label("Loc_115")

    AssignVar("VAR_2", INT(-1))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x115af
    set_current_function("PlayChallengeBattle")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Start challenge battle?', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(36597), UNDEF(0x0), INT(36603), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Start challenge battle?', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(36597), UNDEF(0x0), INT(36603), UNDEF(0x0)],
    )

#Instructions PlayChallengeBattle

    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Iniciar batalha de desafio?', INT(16), INT(22), INT(8)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_143", LoadResult(0))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_143")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_reset_coordinate", [])
    AssignVar("VAR_2", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_144", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_145", equal(LoadResult(0), INT(1)))
    JUMP('Loc_146')

    Label("Loc_144")

    CallFunction("reset_flag_range", [INT(36597), INT(36603)])
    JUMP('Loc_146')

    Label("Loc_145")

    JUMP('Loc_146')

    Label("Loc_146")

    JumpWhenFalse("Loc_147", equal(LoadVar("VAR_1"), INT(0)))
    AssignVar("VAR_2", LoadVar("PARAM_0"))
    SAVERESULT(0)
    Return()
    JUMP('Loc_148')

    Label("Loc_147")

    AssignVar("VAR_2", INT(0))
    SAVERESULT(0)
    Return()

    Label("Loc_148")

    AssignVar("PARAM_0", INT(0))
    Return()
#-------------------------
#original file addr: 0x11799
    set_current_function("FDCardGameLounge")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Seven Hearts', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(950), UNDEF(0x0), INT(405), UNDEF(0x0), INT(1), UNDEF(0x0), 'sys_fdungeon.FDCardGameLoungeCallbackFunc', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDCardGameLounge

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_156")

    JumpWhenFalse("Loc_149", nonequal(LoadVar("VAR_0"), INT(3)))
    CallFunction("menu_create", [INT(0), INT(4), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Seven Hearts', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(3)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_0")])
    CallFunction("menu_open", [INT(0), INT(950), INT(405), INT(1), 'sys_fdungeon.FDCardGameLoungeCallbackFunc'])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_150", LoadResult(0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_150")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_151", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_152", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_153", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_154", equal(LoadResult(0), INT(3)))
    JUMP('Loc_155')

    Label("Loc_151")

    CallFunction("PlayCardBattler", [])
    JUMP('Loc_155')

    Label("Loc_152")

    CallFunction("PlayPoker", [])
    JUMP('Loc_155')

    Label("Loc_153")

    CallFunction("PlayBlackJack", [])
    JUMP('Loc_155')

    Label("Loc_154")

    JUMP('Loc_155')

    Label("Loc_155")

    JUMP('Loc_156')

    Label("Loc_149")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x11973
    set_current_function("PlayCardBattler")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                    <C1>Would you like to play Seven Hearts?', UNDEF(0x0), INT(10), UNDEF(0x0), '                              <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win a round of Seven Hearts.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win five rounds of Seven Hearts.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Play a round of Seven Hearts with a friend.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Play a round of Seven Hearts with a friend and win.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                    <C1>Would you like to play Seven Hearts?', UNDEF(0x0), INT(10), UNDEF(0x0), '                              <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win a round of Seven Hearts.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win five rounds of Seven Hearts.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Play a round of Seven Hearts with a friend.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Play a round of Seven Hearts with a friend and win.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions PlayCardBattler

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", '<I438>')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", '<I438>')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '<I438>')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '<I438>')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", '<I438>')
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")

    Label("Loc_162")

    JumpWhenFalse("Loc_157", nonequal(LoadVar("VAR_0"), INT(1)))
    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Gostaria de jogar Sete Copas?', INT(10), '                              <C3>- Conquistas -<C0>', INT(10), LoadVar("VAR_1"), 'EX: Vença uma rodada de Sete Copas.', INT(10), LoadVar("VAR_2"), 'EX: Vença cinco rodadas de Sete Copas.', INT(10), LoadVar("VAR_3"), 'EX: Jogue uma rodada de Sete Copas com um amigo.', INT(10), LoadVar("VAR_4"), 'EX: Jogue uma rodada de Sete Copas com um amigo e vença.', INT(16), INT(22), INT(8)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_158", LoadResult(0))
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")

    Label("Loc_158")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_6", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_159", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_160", equal(LoadResult(0), INT(1)))
    JUMP('Loc_161')

    Label("Loc_159")

    CallFunction("CARD_BATTLER_START", [INT(65535), INT(65535), INT(65535), INT(65535)])
    CallFunction("minigame_wait", [])
    AssignVar("VAR_6", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")
    JUMP('Loc_161')

    Label("Loc_160")

    JUMP('Loc_161')

    Label("Loc_161")

    JUMP('Loc_162')

    Label("Loc_157")

    AssignVar("VAR_6", INT(-1))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x11c11
    set_current_function("PlayPoker")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                     <C1>Would you like to play poker?', UNDEF(0x0), INT(10), UNDEF(0x0), '                              <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Jack in poker once.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Jack in poker three times.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(881), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                     <C1>Would you like to play poker?', UNDEF(0x0), INT(10), UNDEF(0x0), '                              <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Jack in poker once.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Jack in poker three times.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(881), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions PlayPoker

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", '<I438>')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", '<I438>')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '<I438>')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '<I438>')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_170")

    JumpWhenFalse("Loc_163", nonequal(LoadVar("VAR_0"), INT(1)))
    CallFunction("global_work", [INT(170)])
    JumpWhenFalse("Loc_164", greaterthan(LoadResult(0), INT(0)))
    AssignVar("VAR_5", '<I439>')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_164")

    CallFunction("global_work", [INT(170)])
    JumpWhenFalse("Loc_165", greaterthan(LoadResult(0), INT(2)))
    AssignVar("VAR_5", '<I439>')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_165")

    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '                     <C1>Gostaria de jogar pôquer?', INT(10), '                              <C3>- Conquistas -<C0>', INT(10), LoadVar("VAR_3"), 'EX: Ganhe o prêmio máximo do Jack no pôquer uma vez.', INT(10), LoadVar("VAR_4"), 'EX: Ganhe o prêmio máximo do Jack no pôquer três vezes.', INT(16), INT(22), INT(8)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_166", LoadResult(0))
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")

    Label("Loc_166")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_5", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_167", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_168", equal(LoadResult(0), INT(1)))
    JUMP('Loc_169')

    Label("Loc_167")

    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("POKER_START", [INT(881), INT(0)])
    CallFunction("minigame_wait", [])
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    JUMP('Loc_169')

    Label("Loc_168")

    JUMP('Loc_169')

    Label("Loc_169")

    JUMP('Loc_170')

    Label("Loc_163")

    AssignVar("VAR_5", INT(-1))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x11f08
    set_current_function("PlayBlackJack")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(171), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(171), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                      <C1>Would you like to play blackjack?', UNDEF(0x0), INT(10), UNDEF(0x0), '                                 <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Halle in blackjack once.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Halle in blackjack three times.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(882), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(171), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(171), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(320), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '                      <C1>Would you like to play blackjack?', UNDEF(0x0), INT(10), UNDEF(0x0), '                                 <C3>- Achievements -<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Halle in blackjack once.', UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'EX: Win the biggest prize from Halle in blackjack three times.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(672), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(882), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions PlayBlackJack

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", '<I438>')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", '<I438>')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", '<I438>')
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", '<I438>')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_178")

    JumpWhenFalse("Loc_171", nonequal(LoadVar("VAR_0"), INT(1)))
    CallFunction("global_work", [INT(171)])
    JumpWhenFalse("Loc_172", greaterthan(LoadResult(0), INT(0)))
    AssignVar("VAR_5", '<I439>')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_172")

    CallFunction("global_work", [INT(171)])
    JumpWhenFalse("Loc_173", greaterthan(LoadResult(0), INT(2)))
    AssignVar("VAR_5", '<I439>')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_173")

    CallFunction("mes_coordinate", [INT(-1), INT(320), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '                      <C1>Gostaria de jogar blackjack?', INT(10), '                                 <C3>- Conquistas -<C0>', INT(10), LoadVar("VAR_3"), 'EX: Ganhe o prêmio máximo da Halle no blackjack uma vez.', INT(10), LoadVar("VAR_4"), 'EX: Ganhe o prêmio máximo da Halle no blackjack três vezes.', INT(16), INT(22), INT(8)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(672), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_174", LoadResult(0))
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")

    Label("Loc_174")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_5", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_175", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_176", equal(LoadResult(0), INT(1)))
    JUMP('Loc_177')

    Label("Loc_175")

    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("BLACKJACK_START", [INT(882), INT(0)])
    CallFunction("minigame_wait", [])
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    JUMP('Loc_177')

    Label("Loc_176")

    JUMP('Loc_177')

    Label("Loc_177")

    JUMP('Loc_178')

    Label("Loc_171")

    AssignVar("VAR_5", INT(-1))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x121ff
    set_current_function("PlayFishing")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Spirit's Forest", UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'The Pelagic Reefs', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions PlayFishing

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_185")

    JumpWhenFalse("Loc_179", nonequal(LoadVar("VAR_0"), INT(2)))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("menu_create", [INT(0), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Floresta dos Espíritos', INT(0)])
    CallFunction("flag", [INT(36509)])
    JumpWhenFalse("Loc_180", LoadResult(0))
    CallFunction("menu_additem", [INT(0), 'Os Recifes Pelágicos', INT(1)])

    Label("Loc_180")

    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_181", LoadResult(0))
    AssignVar("VAR_1", INT(2))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_181")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_182", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_183", equal(LoadResult(0), INT(1)))
    JUMP('Loc_184')

    Label("Loc_182")

    AssignVar("VAR_1", INT(6220))
    SAVERESULT(0)
    POP(4)
    Return()
    JUMP('Loc_184')

    Label("Loc_183")

    AssignVar("VAR_1", INT(6221))
    SAVERESULT(0)
    POP(4)
    Return()
    JUMP('Loc_184')

    Label("Loc_184")

    JUMP('Loc_185')

    Label("Loc_179")

    AssignVar("VAR_1", INT(-1))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x123c5
    set_current_function("FDCardGameLoungeCallbackFunc")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(768), UNDEF(0x0), INT(1126), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Play a round of Seven Hearts with four players.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Play Poker using virtual coins.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Play Blackjack using virtual coins.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Return to the Previous Menu', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

#Instructions FDCardGameLoungeCallbackFunc

    CallFunction("mes_coordinate", [INT(-1), INT(768), INT(1126), INT(138)])
    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_186", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_187", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_188", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_189", equal(LoadResult(0), INT(3)))
    JUMP('Loc_190')

    Label("Loc_186")

    Command("Cmd_text_08", [INT(65535), 'Jogue uma rodada de Sete Copas com quatro jogadores.', INT(16), INT(22)])
    JUMP('Loc_190')

    Label("Loc_187")

    Command("Cmd_text_08", [INT(65535), 'Jogue Pôquer usando moedas virtuais.', INT(16), INT(22)])
    JUMP('Loc_190')

    Label("Loc_188")

    Command("Cmd_text_08", [INT(65535), 'Jogue Blackjack usando moedas virtuais.', INT(16), INT(22)])
    JUMP('Loc_190')

    Label("Loc_189")

    Command("Cmd_text_08", [INT(65535), 'Voltar ao Menu Anterior', INT(16), INT(22)])
    JUMP('Loc_190')

    Label("Loc_190")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124c7
    set_current_function("FDHakkingSelect")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(400), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(305), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(301), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(97), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Switch avatar to <C3>Lapis<C0>.', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Switch avatar to <C3>Mare<C0>.', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(600), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(97), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(97), UNDEF(0x0)],
    )

#Instructions FDHakkingSelect

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_200")

    JumpWhenFalse("Loc_191", nonequal(LoadVar("VAR_1"), INT(1)))
    CallFunction("mes_coordinate", [INT(-1), INT(400), INT(-1), INT(-1)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("flag", [INT(305)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("flag", [INT(301)])
    JumpWhenFalse("Loc_192", or3(TopVar("VAR_3"), LoadResult(0)))
    CallFunction("flag", [INT(97)])
    JumpWhenFalse("Loc_193", isfalse(LoadResult(0)))
    CallFunction("menu_additem", [INT(0), 'Mudar avatar para <C3>Lapis<C0>.', INT(10)])
    JUMP('Loc_192')

    Label("Loc_193")

    CallFunction("menu_additem", [INT(0), 'Mudar avatar para <C3>Mare<C0>.', INT(11)])

    Label("Loc_192")

    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(600), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_194", LoadResult(0))
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_194")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_3", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_195", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_196", equal(LoadResult(0), INT(1)))
    JUMP('Loc_197')

    Label("Loc_195")

    AssignVar("VAR_3", LoadVar("PARAM_0"))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_197')

    Label("Loc_196")

    JUMP('Loc_197')

    Label("Loc_197")

    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_198", or2(isfalse(LoadResult(0)), equal(LoadVar("VAR_1"), INT(10))))
    CallFunction("set_flag", [INT(97)])
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_199')

    Label("Loc_198")

    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_199", or2(isfalse(LoadResult(0)), equal(LoadVar("VAR_1"), INT(11))))
    CallFunction("reset_flag", [INT(97)])
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_199")

    JUMP('Loc_200')

    Label("Loc_191")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x127b1
    set_current_function("FDVirtualVacationSelect")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(400), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Begin', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(600), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDVirtualVacationSelect

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_206")

    JumpWhenFalse("Loc_201", nonequal(LoadVar("VAR_1"), INT(1)))
    CallFunction("mes_coordinate", [INT(-1), INT(400), INT(-1), INT(-1)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Começar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(600), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_202", LoadResult(0))
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_202")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_3", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_203", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_204", equal(LoadResult(0), INT(1)))
    JUMP('Loc_205')

    Label("Loc_203")

    AssignVar("VAR_3", LoadVar("PARAM_0"))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_205')

    Label("Loc_204")

    JUMP('Loc_205')

    Label("Loc_205")

    JUMP('Loc_206')

    Label("Loc_201")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1296a
    set_current_function("FDShopSoundSelect")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Märchen Garten Main Menu', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field Exploration', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field Battle', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Command Battle', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Reset All BGM Changes', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(950), UNDEF(0x0), INT(260), UNDEF(0x0), INT(1), UNDEF(0x0), 'sys_fdungeon.FDShopSoundSelectCallbackFunc', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FDShopSoundSelect

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(-1))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_207", nonequal(LoadVar("PARAM_1"), INT(-1)))
    AssignVar("VAR_4", LoadVar("PARAM_1"))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_207")

    CallFunction("menu_create", [INT(0), INT(4), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(0), 'Menu Principal do Märchen Garten', INT(0)])
    JumpWhenFalse("Loc_208", isfalse(and_(LoadVar("PARAM_0"), INT(1))))
    CallFunction("menu_disable_item", [INT(0), INT(0)])

    Label("Loc_208")

    CallFunction("menu_additem", [INT(0), 'Exploração de Campo', INT(1)])
    JumpWhenFalse("Loc_209", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("menu_disable_item", [INT(0), INT(1)])

    Label("Loc_209")

    CallFunction("menu_additem", [INT(0), 'Batalha de Campo', INT(2)])
    JumpWhenFalse("Loc_210", isfalse(and_(LoadVar("PARAM_0"), INT(8))))
    CallFunction("menu_disable_item", [INT(0), INT(2)])

    Label("Loc_210")

    CallFunction("menu_additem", [INT(0), 'Batalha por Comando', INT(3)])
    JumpWhenFalse("Loc_211", isfalse(and_(LoadVar("PARAM_0"), INT(16))))
    CallFunction("menu_disable_item", [INT(0), INT(3)])

    Label("Loc_211")

    CallFunction("menu_additem", [INT(0), 'Redefinir Mudanças de BGM', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(-1)])
    CallFunction("menu_set_cursor_pos", [INT(0), LoadVar("VAR_2")])
    CallFunction("menu_open", [INT(0), INT(950), INT(260), INT(1), 'sys_fdungeon.FDShopSoundSelectCallbackFunc'])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_212", LoadResult(0))
    AssignVar("VAR_4", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_212")

    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_4", LoadVar("VAR_2"))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", LoadVar("VAR_3"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12c21
    set_current_function("FDShopSoundSelectCallbackFunc")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(768), UNDEF(0x0), INT(1126), UNDEF(0x0), INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Restores all BGM selections to their <C3>default<C1>.', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Return to the Support Menu', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

#Instructions FDShopSoundSelectCallbackFunc

    CallFunction("mes_coordinate", [INT(-1), INT(768), INT(1126), INT(138)])
    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_213", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_214", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_215", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_216", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_217", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_218", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_219", equal(LoadResult(0), INT(-1)))
    JUMP('Loc_220')

    Label("Loc_213")

    CallFunction("game_free_dungeon_mes_set", [INT(0)])
    JUMP('Loc_220')

    Label("Loc_214")

    CallFunction("game_free_dungeon_mes_set", [INT(2)])
    JUMP('Loc_220')

    Label("Loc_215")

    CallFunction("game_free_dungeon_mes_set", [INT(3)])
    JUMP('Loc_220')

    Label("Loc_216")

    CallFunction("game_free_dungeon_mes_set", [INT(4)])
    JUMP('Loc_220')

    Label("Loc_217")

    Command("Cmd_text_08", [INT(65535), '<C1>Restaura todas as seleções de BGM para o <C3>padrão<C1>.', INT(16), INT(22)])
    JUMP('Loc_220')

    Label("Loc_218")

    CallFunction("game_free_dungeon_mes_set", [INT(1)])
    JUMP('Loc_220')

    Label("Loc_219")

    Command("Cmd_text_08", [INT(65535), 'Voltar ao Menu de Suporte', INT(16), INT(22)])
    JUMP('Loc_220')

    Label("Loc_220")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12d89
    set_current_function("ShowHelp")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions ShowHelp

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JumpWhenFalse("Loc_221", equal(LoadVar("PARAM_0"), INT(105)))
    CallFunction("HELP_SHOW", [INT(105), INT(0), INT(0), INT(0)])
    JUMP('Loc_222')

    Label("Loc_221")

    JumpWhenFalse("Loc_222", equal(LoadVar("PARAM_0"), INT(106)))
    CallFunction("HELP_SHOW", [INT(106), INT(0), INT(0), INT(0)])

    Label("Loc_222")

    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12e81
    set_current_function("PlaySoundSelectVoice")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(902), UNDEF(0x0), INT(26093), UNDEF(0x0), INT(26094), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(26307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(901), UNDEF(0x0), INT(26037), UNDEF(0x0), INT(26038), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(902), UNDEF(0x0), INT(26095), UNDEF(0x0), INT(26096), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(26308), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(901), UNDEF(0x0), INT(26039), UNDEF(0x0), INT(26040), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(902), UNDEF(0x0), INT(26097), UNDEF(0x0), INT(26098), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(26309), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(901), UNDEF(0x0), INT(26041), UNDEF(0x0), INT(26042), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(902), UNDEF(0x0), INT(26099), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(26310), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(26043), UNDEF(0x0)],
    )

#Instructions PlaySoundSelectVoice

    AssignVar("VAR_1", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_223", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_224", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_225", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_226", equal(LoadResult(0), INT(3)))
    JUMP('Loc_227')

    Label("Loc_223")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_228", LoadResult(0))
    Command("Cmd_sound_22", [INT(902), INT(26093), INT(26094)])
    JUMP('Loc_229')

    Label("Loc_228")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_230", LoadResult(0))
    CallFunction("sound_play_voice", [INT(900), INT(26307), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_229')

    Label("Loc_230")

    Command("Cmd_sound_22", [INT(901), INT(26037), INT(26038)])

    Label("Loc_229")

    JUMP('Loc_227')

    Label("Loc_224")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_231", LoadResult(0))
    Command("Cmd_sound_22", [INT(902), INT(26095), INT(26096)])
    JUMP('Loc_232')

    Label("Loc_231")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_233", LoadResult(0))
    CallFunction("sound_play_voice", [INT(900), INT(26308), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_232')

    Label("Loc_233")

    Command("Cmd_sound_22", [INT(901), INT(26039), INT(26040)])

    Label("Loc_232")

    JUMP('Loc_227')

    Label("Loc_225")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_234", LoadResult(0))
    Command("Cmd_sound_22", [INT(902), INT(26097), INT(26098)])
    JUMP('Loc_235')

    Label("Loc_234")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_236", LoadResult(0))
    CallFunction("sound_play_voice", [INT(900), INT(26309), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_235')

    Label("Loc_236")

    Command("Cmd_sound_22", [INT(901), INT(26041), INT(26042)])

    Label("Loc_235")

    JUMP('Loc_227')

    Label("Loc_226")

    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_237", LoadResult(0))
    CallFunction("sound_play_voice", [INT(902), INT(26099), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_238')

    Label("Loc_237")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_239", LoadResult(0))
    CallFunction("sound_play_voice", [INT(900), INT(26310), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_238')

    Label("Loc_239")

    CallFunction("sound_play_voice", [INT(901), INT(26043), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])

    Label("Loc_238")

    JUMP('Loc_227')

    Label("Loc_227")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x131d2
    set_current_function("ScriptHelp")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36575), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36577), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>About Grimoire Decryption', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The <C3>grim tokens<C1> found during your previous', UNDEF(0x0), INT(10), UNDEF(0x0), 'expedition are items that can be used in <C2>Grimoire', UNDEF(0x0), INT(10), UNDEF(0x0), 'Decryption<C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The more grimoires you decrypt, the greater the', UNDEF(0x0), INT(10), UNDEF(0x0), 'variety of items you can obtain.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Select <C2>Grimoire Decryption<C1> from the menu and try it', UNDEF(0x0), INT(10), UNDEF(0x0), 'for yourself.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36575), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36577), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>About Epstein Workshop', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Press </C><I1011><C1> in the Garten menu to switch over to ', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>Epstein Workshop</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions ScriptHelp

    CallFunction("flag", [INT(36575)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36576)])
    AssignVar("VAR_1", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(36577)])
    JumpWhenFalse("Loc_240", or2(TopVar("VAR_0"), or2(TopVar("VAR_1"), isfalse(LoadResult(0)))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Sobre a Descriptografia de Grimório', INT(16)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>As <C3>fichas grim<C1> achadas na sua expedição anterior', INT(10), 'são itens que podem ser usados na <C2>Descriptografia', INT(10), 'de Grimório<C1>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Quanto mais grimórios você descriptografar, maior a', INT(10), 'variedade de itens que você pode obter.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Selecione <C2>Descriptografia de Grimório<C1> no menu e', INT(10), 'tente você mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_240")

    CallFunction("flag", [INT(36575)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36576)])
    AssignVar("VAR_1", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(36577)])
    JumpWhenFalse("Loc_241", or2(TopVar("VAR_0"), or2(TopVar("VAR_1"), LoadResult(0))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Sobre a Oficina Epstein', INT(16)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Aperte </C><I1011><C1> no menu do Garten para mudar para a ', INT(10), '<C2>Oficina Epstein</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_241")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1351c
    set_current_function("ScriptPlayLimit")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(625), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Floor exploration is currently unavailable due to', UNDEF(0x0), INT(10), UNDEF(0x0), 'maintenance.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions ScriptPlayLimit

    CallFunction("flag", [INT(625)])
    JumpWhenFalse("Loc_242", LoadResult(0))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>A exploração do andar está indisponível no momento', INT(10), 'devido à manutenção.', INT(16)])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_242")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13613
    set_current_function("PomMove")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0)],
    )

#Instructions PomMove

    CallFunction("EMO_PA", [LoadVar("PARAM_1"), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_turn_to_chr", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(1.0), INT(0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13675
    set_current_function("MassEffectMessage")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Gained the Fire Spirit's blessing. Attack power has", UNDEF(0x0), INT(10), UNDEF(0x0), 'increased!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Gained the Earth Spirit's blessing. Defense has", UNDEF(0x0), INT(10), UNDEF(0x0), 'increased!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Gained the Water Spirit's blessing. Arts power has", UNDEF(0x0), INT(10), UNDEF(0x0), 'increased!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Gained the Wind Spirit's blessing. Mobility has", UNDEF(0x0), INT(10), UNDEF(0x0), 'increased!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The monsters dropped something.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Monsters appeared!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Obtained Grim Token x<C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<C1>.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(319), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40370), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>You were bitten by a snake.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>You found a purified spring.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>HP, EP, and CP were fully restored, and the Boost', UNDEF(0x0), INT(10), UNDEF(0x0), 'Gauge was maxed out!', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Gained Aidios' blessing.", UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>You found treasure.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Obtained Grim Token x<C2>', UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<C1>.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(319), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions MassEffectMessage

    JumpWhenFalse("Loc_243", equal(LoadVar("PARAM_7"), INT(0)))
    JUMP('Loc_244')

    Label("Loc_243")

    JumpWhenFalse("Loc_245", equal(LoadVar("PARAM_7"), INT(1)))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    AssignVar("VAR_8", LoadVar("PARAM_6"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_246", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_247", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_248", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_249", equal(LoadResult(0), INT(3)))
    JUMP('Loc_250')

    Label("Loc_246")

    Command("Cmd_text_08", [INT(65535), '<C1>Recebeu a bênção do Espírito do Fogo. Poder de', INT(10), 'ataque aumentou!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_250')

    Label("Loc_247")

    Command("Cmd_text_08", [INT(65535), '<C1>Recebeu a bênção do Espírito da Terra. Defesa', INT(10), 'aumentou!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_250')

    Label("Loc_248")

    Command("Cmd_text_08", [INT(65535), '<C1>Recebeu a bênção do Espírito da Água. Poder de', INT(10), 'Artes aumentou!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_250')

    Label("Loc_249")

    Command("Cmd_text_08", [INT(65535), '<C1>Recebeu a bênção do Espírito do Vento. Mobilidade', INT(10), 'aumentou!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_250')

    Label("Loc_250")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_244')

    Label("Loc_245")

    JumpWhenFalse("Loc_251", equal(LoadVar("PARAM_7"), INT(2)))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    AssignVar("VAR_8", LoadVar("PARAM_4"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_252", equal(LoadResult(0), INT(2)))
    JUMP('Loc_253')

    Label("Loc_252")

    JumpWhenFalse("Loc_254", LoadVar("PARAM_5"))
    Command("Cmd_text_08", [INT(65535), '<C1>Os monstros deixaram cair algo.', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_255')
    JUMP('Loc_253')

    Label("Loc_254")

    Command("Cmd_text_08", [INT(65535), '<C1>Monstros apareceram!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_255')

    Label("Loc_253")

    JUMP('Loc_255')

    Label("Loc_255")

    JumpWhenFalse("Loc_256", LoadVar("PARAM_5"))
    Command("Cmd_unknown_6_16", [INT(0), LoadVar("PARAM_3"), LoadVar("PARAM_2")])

    Label("Loc_256")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_244')

    Label("Loc_251")

    JumpWhenFalse("Loc_257", equal(LoadVar("PARAM_7"), INT(3)))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_unknown_6_16", [LoadVar("PARAM_1")])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_244')

    Label("Loc_257")

    JumpWhenFalse("Loc_258", equal(LoadVar("PARAM_7"), INT(4)))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Obteve Ficha Grim x<C2>', INT(23), LoadVar("PARAM_2"), '<C1>.', INT(16)])
    CallFunction("wait_prompt", [])
    CallFunction("item_add", [INT(319), LoadVar("PARAM_2"), INT(0)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_244')

    Label("Loc_258")

    JumpWhenFalse("Loc_259", equal(LoadVar("PARAM_7"), INT(6)))
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    AssignVar("VAR_8", LoadVar("PARAM_0"))
    AssignVar("VAR_9", 'ランダムタイプ =')
    POP2(2)
    AssignVar("VAR_8", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_260", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_261", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_262", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_263", equal(LoadResult(0), INT(3)))
    JUMP('Loc_264')

    Label("Loc_260")

    CallFunction("sound_play_se", [INT(40370), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Você foi mordido por uma cobra.', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_264')

    Label("Loc_261")

    Command("Cmd_text_08", [INT(65535), '<C1>Você encontrou uma fonte purificada.', INT(16)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>HP, EP e CP foram totalmente restaurados, e a Barra', INT(10), 'de Boost foi maximizada!', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_264')

    Label("Loc_262")

    Command("Cmd_text_08", [INT(65535), '<C1>Recebeu a bênção de Aidios.', INT(16)])
    CallFunction("wait_prompt", [])
    JUMP('Loc_264')

    Label("Loc_263")

    Command("Cmd_text_08", [INT(65535), '<C1>Você encontrou um tesouro.', INT(16)])
    CallFunction("wait_prompt", [])
    Command("Cmd_unknown_6_16", [LoadVar("PARAM_1")])
    Command("Cmd_text_08", [INT(65535), '<C1>Obteve Ficha Grim x<C2>', INT(23), LoadVar("PARAM_2"), '<C1>.', INT(16)])
    CallFunction("wait_prompt", [])
    CallFunction("item_add", [INT(319), LoadVar("PARAM_2"), INT(0)])
    JUMP('Loc_264')

    Label("Loc_264")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_244')

    Label("Loc_259")

    JumpWhenFalse("Loc_244", equal(LoadVar("PARAM_7"), INT(9)))

    Label("Loc_244")

    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13e33
    set_current_function("MassWarp")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(493), UNDEF(0x0), INT(170), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(170), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(170), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40449), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(170), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(494), UNDEF(0x0), INT(170), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(170), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(170), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40450), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions MassWarp

    CallFunction("effect_play", [INT(65535), INT(493), INT(170), INT(0), FLOAT(0.0), LoadVar("PARAM_0")])
    CallFunction("effect_attach_chr", [INT(65535), INT(170), LoadVar("PARAM_4"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(170), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(40449), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.9499998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), FLOAT(0.0)])
    CallFunction("chr_set_alpha", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [LoadVar("PARAM_4"), INT(170), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(494), INT(170), INT(0), FLOAT(0.0), LoadVar("PARAM_0")])
    CallFunction("effect_attach_chr", [INT(65535), INT(170), LoadVar("PARAM_4"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(170), FLOAT(1.5), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [LoadVar("PARAM_4"), FLOAT(1.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(40450), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14168
    set_current_function("MassRandDying")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65531), UNDEF(0x0), INT(7), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions MassRandDying

    CallFunction("chr_status_set", [INT(65531), INT(7), INT(1)])
    CallFunction("chr_vibrate", [LoadVar("PARAM_0"), FLOAT(0.5), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x141c0
    set_current_function("MassRandHeal")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65531), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions MassRandHeal

    CallFunction("chr_status_set", [INT(65531), INT(4), INT(0)])
    CallFunction("btl_sboost_gauge_add_value", [INT(300)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x141ff
    set_current_function("GetShopCharaID")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

#Instructions GetShopCharaID

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_265", LoadResult(0))
    AssignVar("VAR_1", INT(902))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_265")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_266", LoadResult(0))
    AssignVar("VAR_1", INT(900))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_266")

    JumpWhenFalse("Loc_267", equal(LoadVar("VAR_0"), INT(900)))
    CallFunction("flag", [INT(32240)])
    JumpWhenFalse("Loc_267", LoadResult(0))
    AssignVar("VAR_1", INT(901))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("reset_flag", [INT(36581)])

    Label("Loc_267")

    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x142b5
    set_current_function("SetDefaultAvatarCharaID")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(820), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(821), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(822), UNDEF(0x0)],
    )

#Instructions SetDefaultAvatarCharaID

    CallFunction("game_set_free_dungeon_avatar_chara", [INT(0), INT(820)])
    CallFunction("game_set_free_dungeon_avatar_chara", [INT(1), INT(821)])
    CallFunction("game_set_free_dungeon_avatar_chara", [INT(2), INT(822)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1430f
    set_current_function("AvatarMenu")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Epstein Workshop: Towa', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Epstein Workshop: Mirabel', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Epstein Workshop: Altina', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Grimoire Decryption: Lapis', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Grimoire Decryption: Altina', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions AvatarMenu

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_280")

    JumpWhenFalse("Loc_268", isfalse(LoadVar("VAR_0")))
    CallFunction("menu_create", [INT(1), INT(0), INT(0), INT(28)])
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_269", LoadResult(0))
    CallFunction("menu_additem", [INT(1), 'Oficina Epstein: Towa', INT(0)])
    JUMP('Loc_270')

    Label("Loc_269")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_271", LoadResult(0))
    CallFunction("menu_additem", [INT(1), 'Oficina Epstein: Mirabel', INT(0)])
    JUMP('Loc_270')

    Label("Loc_271")

    CallFunction("menu_additem", [INT(1), 'Oficina Epstein: Altina', INT(0)])

    Label("Loc_270")

    CallFunction("flag", [INT(63)])
    JumpWhenFalse("Loc_272", LoadResult(0))
    CallFunction("menu_additem", [INT(1), 'Descriptografia de Grimório: Lapis', INT(1)])
    JUMP('Loc_273')

    Label("Loc_272")

    CallFunction("menu_additem", [INT(1), 'Descriptografia de Grimório: Altina', INT(1)])

    Label("Loc_273")

    CallFunction("AvatarPlayer", [INT(0), INT(0)])
    CallFunction("AvatarPlayer", [INT(0), INT(1)])
    CallFunction("AvatarPlayer", [INT(0), INT(2)])
    CallFunction("menu_set_cursor_pos", [INT(1), LoadVar("VAR_1")])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_274", isfalse(LoadResult(0)))
    AssignVar("VAR_2", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_275", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_276", equal(LoadResult(0), INT(1)))
    JUMP('Loc_277')

    Label("Loc_275")

    CallFunction("EpsteinMenu", [])
    JUMP('Loc_278')

    Label("Loc_276")

    CallFunction("GrimoireMenu", [])
    JUMP('Loc_278')

    Label("Loc_277")

    CallFunction("AvatarSelect", [LoadVar("VAR_1")])
    JUMP('Loc_278')

    Label("Loc_278")

    JUMP('Loc_279')

    Label("Loc_274")

    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")

    Label("Loc_279")

    JUMP('Loc_280')

    Label("Loc_268")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x145da
    set_current_function("EpsteinMenu")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Towa</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Mirabel</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Altina</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Towa', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(33541), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Mirabel', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Towa</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Mirabel</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Epstein Workshop: <c950>Altina</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Towa', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(33541), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Mirabel', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36580), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36581), UNDEF(0x0)],
    )

#Instructions EpsteinMenu

    CallFunction("mes_coordinate", [INT(-1), INT(350), INT(-1), INT(-1)])
    CallFunction("flag", [INT(36580)])
    JumpWhenFalse("Loc_281", LoadResult(0))
    Command("Cmd_text_08", [INT(65535), 'Oficina Epstein: <c950>Towa</C>', INT(16), INT(8)])
    JUMP('Loc_282')

    Label("Loc_281")

    CallFunction("flag", [INT(36581)])
    JumpWhenFalse("Loc_283", LoadResult(0))
    Command("Cmd_text_08", [INT(65535), 'Oficina Epstein: <c950>Mirabel</C>', INT(16), INT(8)])
    JUMP('Loc_282')

    Label("Loc_283")

    Command("Cmd_text_08", [INT(65535), 'Oficina Epstein: <c950>Altina</C>', INT(16), INT(8)])

    Label("Loc_282")

    CallFunction("menu_create", [INT(2), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(2), 'Altina', INT(0)])
    CallFunction("menu_additem", [INT(2), 'Towa', INT(1)])
    CallFunction("flag", [INT(33541)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32240)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_284", or3(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("menu_additem", [INT(2), 'Mirabel', INT(2)])

    Label("Loc_284")

    CallFunction("menu_open", [INT(2), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(2)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(2)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_285", isfalse(LoadResult(0)))
    CallFunction("reset_flag", [INT(36580)])
    CallFunction("reset_flag", [INT(36581)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_286", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_287", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_288", equal(LoadResult(0), INT(2)))
    JUMP('Loc_289')

    Label("Loc_286")

    JUMP('Loc_289')

    Label("Loc_287")

    CallFunction("set_flag", [INT(36580)])
    JUMP('Loc_289')

    Label("Loc_288")

    CallFunction("set_flag", [INT(36581)])
    JUMP('Loc_289')

    Label("Loc_289")

    JUMP('Loc_285')

    Label("Loc_285")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x148ba
    set_current_function("GrimoireMenu")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Grimoire Decryption: <c950>Lapis</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Grimoire Decryption: <c950>Altina</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Lapis', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Grimoire Decryption: <c950>Lapis</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Grimoire Decryption: <c950>Altina</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Lapis', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

#Instructions GrimoireMenu

    CallFunction("mes_coordinate", [INT(-1), INT(350), INT(-1), INT(-1)])
    CallFunction("flag", [INT(63)])
    JumpWhenFalse("Loc_290", LoadResult(0))
    Command("Cmd_text_08", [INT(65535), 'Descriptografia de Grimório: <c950>Lapis</C>', INT(16), INT(8)])
    JUMP('Loc_291')

    Label("Loc_290")

    Command("Cmd_text_08", [INT(65535), 'Descriptografia de Grimório: <c950>Altina</C>', INT(16), INT(8)])

    Label("Loc_291")

    CallFunction("menu_create", [INT(2), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(2), 'Lapis', INT(0)])
    CallFunction("menu_additem", [INT(2), 'Altina', INT(1)])
    CallFunction("menu_open", [INT(2), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(2)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(2)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_292", isfalse(LoadResult(0)))
    CallFunction("reset_flag", [INT(63)])
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_293", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_294", equal(LoadResult(0), INT(1)))
    JUMP('Loc_295')

    Label("Loc_293")

    CallFunction("set_flag", [INT(63)])
    JUMP('Loc_295')

    Label("Loc_294")

    JUMP('Loc_295')

    Label("Loc_295")

    JUMP('Loc_292')

    Label("Loc_292")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x14aaf
    set_current_function("AvatarSelect")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Van, Shackled Hero', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina, Black Rabbit Mage', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Lapis, White Doll Princess', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4911), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Agnès, Saint in Pure White', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4915), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), "Elaine, Beauty's Blade", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4913), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4910), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Rean, Divine Blade of Ash', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4912), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4914), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Rufus, Black Apostate', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(450), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(820), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(821), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(822), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(823), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(824), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(825), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(826), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(827), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(828), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(350), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Van, Shackled Hero', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Altina, Black Rabbit Mage', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Lapis, White Doll Princess', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4911), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Agnès, Saint in Pure White', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4915), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), "Elaine, Beauty's Blade", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4913), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4910), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Rean, Divine Blade of Ash', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4912), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4914), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Rufus, Black Apostate', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(450), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(820), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(821), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(822), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(823), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(824), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(825), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(826), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(827), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(828), UNDEF(0x0)],
    )

#Instructions AvatarSelect

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", subtract(LoadVar("PARAM_0"), INT(2)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("mes_coordinate", [INT(-1), INT(350), INT(-1), INT(-1)])
    CallFunction("AvatarPlayer", [INT(1), LoadVar("VAR_1")])
    CallFunction("menu_create", [INT(2), INT(0), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(2), 'Van, Herói Acorrentado', INT(0)])
    CallFunction("menu_additem", [INT(2), 'Altina, Maga do Coelho Negro', INT(1)])
    CallFunction("menu_additem", [INT(2), 'Lapis, Princesa Boneca Branca', INT(2)])
    CallFunction("item_count_get", [INT(4911)])
    JumpWhenFalse("Loc_296", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Agnès, Santa de Branco Puro', INT(3)])

    Label("Loc_296")

    CallFunction("item_count_get", [INT(4915)])
    JumpWhenFalse("Loc_297", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Elaine, Espada da Beleza', INT(4)])

    Label("Loc_297")

    CallFunction("item_count_get", [INT(4913)])
    JumpWhenFalse("Loc_298", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Shizuna, Espada Divina de Prata', INT(5)])

    Label("Loc_298")

    CallFunction("item_count_get", [INT(4910)])
    JumpWhenFalse("Loc_299", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Rean, Espada Divina das Cinzas', INT(6)])

    Label("Loc_299")

    CallFunction("item_count_get", [INT(4912)])
    JumpWhenFalse("Loc_300", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Kevin, Mão Guardiã da Gralsritter', INT(7)])

    Label("Loc_300")

    CallFunction("item_count_get", [INT(4914)])
    JumpWhenFalse("Loc_301", greaterthan(LoadResult(0), INT(0)))
    CallFunction("menu_additem", [INT(2), 'Rufus, Apóstata Negro', INT(8)])

    Label("Loc_301")

    CallFunction("menu_open", [INT(2), INT(-1), INT(450), INT(1), ''])
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("menu_wait", [INT(2)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(2)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("menu_is_canceled", [INT(2)])
    JumpWhenFalse("Loc_302", isfalse(LoadResult(0)))
    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_303", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_304", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_305", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_306", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_307", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_308", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_309", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_310", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_311", equal(LoadResult(0), INT(8)))
    JUMP('Loc_302')

    Label("Loc_303")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(820)])
    JUMP('Loc_302')

    Label("Loc_304")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(821)])
    JUMP('Loc_302')

    Label("Loc_305")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(822)])
    JUMP('Loc_302')

    Label("Loc_306")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(823)])
    JUMP('Loc_302')

    Label("Loc_307")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(824)])
    JUMP('Loc_302')

    Label("Loc_308")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(825)])
    JUMP('Loc_302')

    Label("Loc_309")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(826)])
    JUMP('Loc_302')

    Label("Loc_310")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(827)])
    JUMP('Loc_302')

    Label("Loc_311")

    CallFunction("game_set_free_dungeon_avatar_chara", [LoadVar("VAR_1"), INT(828)])
    JUMP('Loc_302')

    Label("Loc_302")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14f71
    set_current_function("AvatarPlayer")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Van, Shackled Hero', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Lapis, White Doll Princess', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Van Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Rufus, Black Apostate', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Van, Shackled Hero', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Lapis, White Doll Princess', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Rean Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Rufus, Black Apostate', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Van, Shackled Hero', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Lapis, White Doll Princess', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Kevin Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Rufus, Black Apostate', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Van Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Rean Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Kevin Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Van, Shackled Hero', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Lapis, White Doll Princess', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Van Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Van Route): Rufus, Black Apostate', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Van, Shackled Hero', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Lapis, White Doll Princess', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Rean Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Rean Route): Rufus, Black Apostate', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Van, Shackled Hero', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Altina, Black Rabbit Mage', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Lapis, White Doll Princess', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Agnès, Saint in Pure White', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), "Player (Kevin Route): Elaine, Beauty's Blade", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Shizuna, Divine Blade of Silver', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Rean, Divine Blade of Ash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Kevin, Gralsritter Guardian Hand', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Player (Kevin Route): Rufus, Black Apostate', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Van Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Van Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Rean Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Rean Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Van, Shackled Hero</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Altina, Black Rabbit Mage</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Lapis, White Doll Princess</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Agnès, Saint in Pure White</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "Player (Kevin Route): <c950>Elaine, Beauty's Blade</C>", UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Shizuna, Divine Blade of Silver</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Rean, Divine Blade of Ash</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Kevin, Gralsritter Guardian', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hand</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Player (Kevin Route): <c950>Rufus, Black Apostate</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

#Instructions AvatarPlayer

    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("game_get_free_dungeon_avatar_chara", [LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_312", equal(LoadVar("VAR_2"), INT(65535)))
    CallFunction("SetDefaultAvatarCharaID", [])
    CallFunction("game_get_free_dungeon_avatar_chara", [LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_312")

    AssignVar("VAR_3", LoadVar("PARAM_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_313", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_314", equal(LoadResult(0), INT(1)))
    JUMP('Loc_315')

    Label("Loc_313")

    AssignVar("VAR_3", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_316", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_317", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_318", equal(LoadResult(0), INT(2)))
    JUMP('Loc_319')

    Label("Loc_316")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_320", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_321", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_322", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_323", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_324", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_325", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_326", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_327", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_328", equal(LoadResult(0), INT(828)))
    JUMP('Loc_329')

    Label("Loc_320")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Van, Herói Acorrentado', INT(2)])
    JUMP('Loc_329')

    Label("Loc_321")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Altina, Maga do Coelho Negro', INT(2)])
    JUMP('Loc_329')

    Label("Loc_322")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Lapis, Princesa Boneca Branca', INT(2)])
    JUMP('Loc_329')

    Label("Loc_323")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Agnès, Santa de Branco Puro', INT(2)])
    JUMP('Loc_329')

    Label("Loc_324")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Elaine, Espada da Beleza', INT(2)])
    JUMP('Loc_329')

    Label("Loc_325")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Shizuna, Espada Divina de Prata', INT(2)])
    JUMP('Loc_329')

    Label("Loc_326")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Rean, Espada Divina das Cinzas', INT(2)])
    JUMP('Loc_329')

    Label("Loc_327")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Kevin, Mão Guardiã da Gralsritter', INT(2)])
    JUMP('Loc_329')

    Label("Loc_328")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Van): Rufus, Apóstata Negro', INT(2)])
    JUMP('Loc_329')

    Label("Loc_329")

    JUMP('Loc_319')

    Label("Loc_317")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_330", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_331", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_332", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_333", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_334", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_335", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_336", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_337", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_338", equal(LoadResult(0), INT(828)))
    JUMP('Loc_339')

    Label("Loc_330")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Van, Herói Acorrentado', INT(3)])
    JUMP('Loc_339')

    Label("Loc_331")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Altina, Maga do Coelho Negro', INT(3)])
    JUMP('Loc_339')

    Label("Loc_332")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Lapis, Princesa Boneca Branca', INT(3)])
    JUMP('Loc_339')

    Label("Loc_333")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Agnès, Santa de Branco Puro', INT(3)])
    JUMP('Loc_339')

    Label("Loc_334")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Elaine, Espada da Beleza', INT(3)])
    JUMP('Loc_339')

    Label("Loc_335")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Shizuna, Espada Divina de Prata', INT(3)])
    JUMP('Loc_339')

    Label("Loc_336")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Rean, Espada Divina das Cinzas', INT(3)])
    JUMP('Loc_339')

    Label("Loc_337")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Kevin, Mão Guardiã da Gralsritter', INT(3)])
    JUMP('Loc_339')

    Label("Loc_338")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Rean): Rufus, Apóstata Negro', INT(3)])
    JUMP('Loc_339')

    Label("Loc_339")

    JUMP('Loc_319')

    Label("Loc_318")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_340", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_341", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_342", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_343", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_344", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_345", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_346", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_347", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_348", equal(LoadResult(0), INT(828)))
    JUMP('Loc_349')

    Label("Loc_340")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Van, Herói Acorrentado', INT(4)])
    JUMP('Loc_349')

    Label("Loc_341")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Altina, Maga do Coelho Negro', INT(4)])
    JUMP('Loc_349')

    Label("Loc_342")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Lapis, Princesa Boneca Branca', INT(4)])
    JUMP('Loc_349')

    Label("Loc_343")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Agnès, Santa de Branco Puro', INT(4)])
    JUMP('Loc_349')

    Label("Loc_344")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Elaine, Espada da Beleza', INT(4)])
    JUMP('Loc_349')

    Label("Loc_345")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Shizuna, Espada Divina de Prata', INT(4)])
    JUMP('Loc_349')

    Label("Loc_346")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Rean, Espada Divina das Cinzas', INT(4)])
    JUMP('Loc_349')

    Label("Loc_347")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Kevin, Mão Guardiã da Gralsritter', INT(4)])
    JUMP('Loc_349')

    Label("Loc_348")

    CallFunction("menu_additem", [INT(1), 'Jogador (Rota Kevin): Rufus, Apóstata Negro', INT(4)])
    JUMP('Loc_349')

    Label("Loc_349")

    JUMP('Loc_319')

    Label("Loc_319")

    JUMP('Loc_315')

    Label("Loc_314")

    AssignVar("VAR_3", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_350", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_351", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_352", equal(LoadResult(0), INT(2)))
    JUMP('Loc_353')

    Label("Loc_350")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_354", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_355", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_356", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_357", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_358", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_359", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_360", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_361", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_362", equal(LoadResult(0), INT(828)))
    JUMP('Loc_363')

    Label("Loc_354")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Van, Herói Acorrentado</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_355")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Altina, Maga do Coelho Negro</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_356")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Lapis, Princesa Boneca Branca</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_357")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Agnès, Santa de Branco Puro</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_358")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Elaine, Espada da Beleza</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_359")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Shizuna, Espada Divina de Prata</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_360")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Rean, Espada Divina das Cinzas</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_361")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Kevin, Mão Guardiã da', INT(10), 'Gralsritter</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_362")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Van): <c950>Rufus, Apóstata Negro</C>', INT(16), INT(8)])
    JUMP('Loc_363')

    Label("Loc_363")

    JUMP('Loc_353')

    Label("Loc_351")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_364", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_365", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_366", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_367", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_368", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_369", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_370", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_371", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_372", equal(LoadResult(0), INT(828)))
    JUMP('Loc_373')

    Label("Loc_364")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Van, Herói Acorrentado</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_365")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Altina, Maga do Coelho Negro</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_366")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Lapis, Princesa Boneca Branca</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_367")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Agnès, Santa de Branco Puro</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_368")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Elaine, Espada da Beleza</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_369")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Shizuna, Espada Divina de Prata</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_370")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Rean, Espada Divina das Cinzas</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_371")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Kevin, Mão Guardiã da', INT(10), 'Gralsritter</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_372")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Rean): <c950>Rufus, Apóstata Negro</C>', INT(16), INT(8)])
    JUMP('Loc_373')

    Label("Loc_373")

    JUMP('Loc_353')

    Label("Loc_352")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_374", equal(LoadResult(0), INT(820)))
    JumpWhenTrue("Loc_375", equal(LoadResult(0), INT(821)))
    JumpWhenTrue("Loc_376", equal(LoadResult(0), INT(822)))
    JumpWhenTrue("Loc_377", equal(LoadResult(0), INT(823)))
    JumpWhenTrue("Loc_378", equal(LoadResult(0), INT(824)))
    JumpWhenTrue("Loc_379", equal(LoadResult(0), INT(825)))
    JumpWhenTrue("Loc_380", equal(LoadResult(0), INT(826)))
    JumpWhenTrue("Loc_381", equal(LoadResult(0), INT(827)))
    JumpWhenTrue("Loc_382", equal(LoadResult(0), INT(828)))
    JUMP('Loc_383')

    Label("Loc_374")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Van, Herói Acorrentado</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_375")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Altina, Maga do Coelho Negro</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_376")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Lapis, Princesa Boneca Branca</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_377")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Agnès, Santa de Branco Puro</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_378")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Elaine, Espada da Beleza</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_379")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Shizuna, Espada Divina de Prata</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_380")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Rean, Espada Divina das Cinzas</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_381")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Kevin, Mão Guardiã da', INT(10), 'Gralsritter</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_382")

    Command("Cmd_text_08", [INT(65535), 'Jogador (Rota Kevin): <c950>Rufus, Apóstata Negro</C>', INT(16), INT(8)])
    JUMP('Loc_383')

    Label("Loc_383")

    JUMP('Loc_353')

    Label("Loc_353")

    JUMP('Loc_315')

    Label("Loc_315")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15ba7
    set_current_function("PlayAvatarVoice")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.GetCurrentRealPartyID', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayAvatarVoice

    AssignVar("VAR_1", UNDEF(0x0))
    CallFunctionFromAnotherScript("system", "GetCurrentRealPartyID", [])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_384", equal(LoadVar("VAR_1"), INT(0)))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JUMP('Loc_385')

    Label("Loc_384")

    JumpWhenFalse("Loc_386", equal(LoadVar("VAR_1"), INT(1)))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JUMP('Loc_385')

    Label("Loc_386")

    JumpWhenFalse("Loc_385", equal(LoadVar("VAR_1"), INT(2)))
    AssignVar("VAR_2", INT(2))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_385")

    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("game_get_free_dungeon_avatar_chara", [LoadVar("VAR_1")])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_387", equal(LoadVar("VAR_2"), INT(65535)))
    CallFunction("SetDefaultAvatarCharaID", [])
    CallFunction("game_get_free_dungeon_avatar_chara", [LoadVar("VAR_1")])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_387")

    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", LoadVar("PARAM_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_388", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_389", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_390", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_391", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_392", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_393", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_394", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_395", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_396", equal(LoadResult(0), INT(9)))
    JUMP('Loc_397')

    Label("Loc_388")

    JumpWhenFalse("Loc_398", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20056))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20057))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_398")

    JumpWhenFalse("Loc_400", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20867))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20868))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_400")

    JumpWhenFalse("Loc_401", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21637))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21638))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_401")

    JumpWhenFalse("Loc_402", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20121))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20122))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_402")

    JumpWhenFalse("Loc_403", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20551))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20552))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_403")

    JumpWhenFalse("Loc_404", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20621))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20622))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_404")

    JumpWhenFalse("Loc_405", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20805))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20806))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_405")

    JumpWhenFalse("Loc_406", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21037))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21038))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_399')

    Label("Loc_406")

    JumpWhenFalse("Loc_399", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21202))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21203))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_399")

    Command("Cmd_sound_22", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    JUMP('Loc_397')

    Label("Loc_389")

    JumpWhenFalse("Loc_407", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20058))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20059))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_407")

    JumpWhenFalse("Loc_409", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20869))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20870))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_409")

    JumpWhenFalse("Loc_410", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21639))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21640))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_410")

    JumpWhenFalse("Loc_411", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20123))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20124))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_411")

    JumpWhenFalse("Loc_412", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20553))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20554))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_412")

    JumpWhenFalse("Loc_413", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20623))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20624))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_413")

    JumpWhenFalse("Loc_414", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20807))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20808))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_414")

    JumpWhenFalse("Loc_415", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21039))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21040))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_408')

    Label("Loc_415")

    JumpWhenFalse("Loc_408", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21204))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21205))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_408")

    Command("Cmd_sound_22", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    JUMP('Loc_397')

    Label("Loc_390")

    JumpWhenFalse("Loc_416", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20060))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20061))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_416")

    JumpWhenFalse("Loc_418", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20871))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20872))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_418")

    JumpWhenFalse("Loc_419", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21641))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21642))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_419")

    JumpWhenFalse("Loc_420", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20125))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20126))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_420")

    JumpWhenFalse("Loc_421", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20555))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20556))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_421")

    JumpWhenFalse("Loc_422", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20625))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20626))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_422")

    JumpWhenFalse("Loc_423", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20809))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(20810))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_423")

    JumpWhenFalse("Loc_424", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21041))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21042))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_417')

    Label("Loc_424")

    JumpWhenFalse("Loc_417", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21206))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(21207))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_417")

    Command("Cmd_sound_22", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    JUMP('Loc_397')

    Label("Loc_391")

    JumpWhenFalse("Loc_425", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20062))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_425")

    JumpWhenFalse("Loc_427", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20873))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_427")

    JumpWhenFalse("Loc_428", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21643))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_428")

    JumpWhenFalse("Loc_429", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20127))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_429")

    JumpWhenFalse("Loc_430", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20557))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_430")

    JumpWhenFalse("Loc_431", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20627))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_431")

    JumpWhenFalse("Loc_432", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20811))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_432")

    JumpWhenFalse("Loc_433", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21043))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_426')

    Label("Loc_433")

    JumpWhenFalse("Loc_426", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21208))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_426")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_392")

    JumpWhenFalse("Loc_434", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20063))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_434")

    JumpWhenFalse("Loc_436", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20874))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_436")

    JumpWhenFalse("Loc_437", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21644))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_437")

    JumpWhenFalse("Loc_438", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20128))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_438")

    JumpWhenFalse("Loc_439", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20558))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_439")

    JumpWhenFalse("Loc_440", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20628))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_440")

    JumpWhenFalse("Loc_441", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20812))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_441")

    JumpWhenFalse("Loc_442", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21044))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_435')

    Label("Loc_442")

    JumpWhenFalse("Loc_435", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21209))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_435")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_393")

    JumpWhenFalse("Loc_443", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20064))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_443")

    JumpWhenFalse("Loc_445", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20875))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_445")

    JumpWhenFalse("Loc_446", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21645))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_446")

    JumpWhenFalse("Loc_447", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20129))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_447")

    JumpWhenFalse("Loc_448", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20559))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_448")

    JumpWhenFalse("Loc_449", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20629))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_449")

    JumpWhenFalse("Loc_450", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20813))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_450")

    JumpWhenFalse("Loc_451", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21045))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_444')

    Label("Loc_451")

    JumpWhenFalse("Loc_444", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21210))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_444")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_394")

    JumpWhenFalse("Loc_452", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20065))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_452")

    JumpWhenFalse("Loc_454", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20876))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_454")

    JumpWhenFalse("Loc_455", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21646))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_455")

    JumpWhenFalse("Loc_456", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20130))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_456")

    JumpWhenFalse("Loc_457", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20560))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_457")

    JumpWhenFalse("Loc_458", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20630))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_458")

    JumpWhenFalse("Loc_459", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20814))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_459")

    JumpWhenFalse("Loc_460", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21046))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_453')

    Label("Loc_460")

    JumpWhenFalse("Loc_453", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21211))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_453")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_395")

    JumpWhenFalse("Loc_461", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20066))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_461")

    JumpWhenFalse("Loc_463", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20877))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_463")

    JumpWhenFalse("Loc_464", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21647))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_464")

    JumpWhenFalse("Loc_465", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20131))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_465")

    JumpWhenFalse("Loc_466", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20561))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_466")

    JumpWhenFalse("Loc_467", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20631))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_467")

    JumpWhenFalse("Loc_468", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20815))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_468")

    JumpWhenFalse("Loc_469", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21047))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_462')

    Label("Loc_469")

    JumpWhenFalse("Loc_462", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21212))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_462")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_396")

    JumpWhenFalse("Loc_470", equal(LoadVar("VAR_2"), INT(820)))
    AssignVar("VAR_5", INT(20026))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_470")

    JumpWhenFalse("Loc_472", equal(LoadVar("VAR_2"), INT(821)))
    AssignVar("VAR_5", INT(20851))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_472")

    JumpWhenFalse("Loc_473", equal(LoadVar("VAR_2"), INT(822)))
    AssignVar("VAR_5", INT(21630))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_473")

    JumpWhenFalse("Loc_474", equal(LoadVar("VAR_2"), INT(823)))
    AssignVar("VAR_5", INT(20104))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_474")

    JumpWhenFalse("Loc_475", equal(LoadVar("VAR_2"), INT(824)))
    AssignVar("VAR_5", INT(20534))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_475")

    JumpWhenFalse("Loc_476", equal(LoadVar("VAR_2"), INT(825)))
    AssignVar("VAR_5", INT(20604))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_476")

    JumpWhenFalse("Loc_477", equal(LoadVar("VAR_2"), INT(826)))
    AssignVar("VAR_5", INT(20781))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_477")

    JumpWhenFalse("Loc_478", equal(LoadVar("VAR_2"), INT(827)))
    AssignVar("VAR_5", INT(21012))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    JUMP('Loc_471')

    Label("Loc_478")

    JumpWhenFalse("Loc_471", equal(LoadVar("VAR_2"), INT(828)))
    AssignVar("VAR_5", INT(21182))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")

    Label("Loc_471")

    CallFunction("sound_play_voice", [LoadVar("VAR_2"), LoadVar("VAR_3"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    JUMP('Loc_397')

    Label("Loc_397")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16a57
    set_current_function("ShopTutorialCheck")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36575), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35230), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35231), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36506), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36633), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36507), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36634), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36508), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36635), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36636), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36637), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36510), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36638), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36540), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36639), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(33568), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36640), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36595), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

#Instructions ShopTutorialCheck

    CallFunction("flag", [INT(36575)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36576)])
    JumpWhenFalse("Loc_479", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_479")

    CallFunction("flag", [INT(35230)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(35231)])
    JumpWhenFalse("Loc_480", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_480")

    CallFunction("flag", [INT(36506)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36633)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_481", or2(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_481")

    CallFunction("flag", [INT(36507)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36634)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_482", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    JumpWhenFalse("Loc_482", isfalse(LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_482")

    CallFunction("flag", [INT(36508)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36635)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_483", or2(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_483")

    CallFunction("flag", [INT(36509)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36636)])
    JumpWhenFalse("Loc_484", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_484")

    CallFunction("flag", [INT(36509)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36637)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_485", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36594)])
    JumpWhenFalse("Loc_485", isfalse(LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_485")

    CallFunction("flag", [INT(36510)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36638)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_486", or2(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_486")

    CallFunction("flag", [INT(36540)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36639)])
    JumpWhenFalse("Loc_487", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_487")

    CallFunction("flag", [INT(33568)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36640)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36595)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_488", or2(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_488")

    AssignVar("VAR_0", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16efe
    set_current_function("AreaTutorialCheck")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36630), UNDEF(0x0)],
    )

#Instructions AreaTutorialCheck

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36630)])
    JumpWhenFalse("Loc_489", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_489")

    AssignVar("VAR_0", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16f45
    set_current_function("MassTutorialCheck")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36631), UNDEF(0x0)],
    )

#Instructions MassTutorialCheck

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36631)])
    JumpWhenFalse("Loc_490", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_490")

    AssignVar("VAR_0", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16f8c
    set_current_function("MassEndTutorialCheck")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36632), UNDEF(0x0)],
    )

#Instructions MassEndTutorialCheck

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36632)])
    JumpWhenFalse("Loc_491", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_491")

    AssignVar("VAR_0", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16fd3
    set_current_function("ScriptTutorial")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36630), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>This is the area selection screen.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Ahh. So it shows us ascending the castle as we make', UNDEF(0x0), INT(10), UNDEF(0x0), 'our way through the Garten.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), '<K>By the way, uh, is this piece...me?', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>Yes, that's the player character. It was provided by the", UNDEF(0x0), INT(10), UNDEF(0x0), 'foundation.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B[7]>', UNDEF(0x0), "<KR>To be more precise, it's an avatar modeled after you,", UNDEF(0x0), INT(10), UNDEF(0x0), 'Mr. Arkride.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(900), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>Oh, and FYI, your class is called 'Shackled Hero.'", UNDEF(0x0), INT(10), UNDEF(0x0), 'Pretty sweet name, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K>Ugh. Why do I get the feeling you're enjoyin' this?", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(900), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "<KR>That's 'cause I am! ☆", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), '<KR>Incidentally, access to the Garten will be denied if', UNDEF(0x0), INT(10), UNDEF(0x0), 'you try using a normal avatar.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>As the saying goes, 'When in Calvard, do as the", UNDEF(0x0), INT(10), UNDEF(0x0), "Calvardians do.' That's the prerequisite to conquering", UNDEF(0x0), INT(10), UNDEF(0x0), 'this world.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Well, if that's how the game works, we'll just have to", UNDEF(0x0), INT(10), UNDEF(0x0), 'roll with it.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Okay. So first, I gotta step through the door in front', UNDEF(0x0), INT(10), UNDEF(0x0), 'of me, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Yes, if you would.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36630), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36631), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>What is this place...?', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>This is the First Domain's board.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), '<KR>The player is allowed to move one tile per turn.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(900), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>There's a max of three movement options.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(900), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Up and right, up and left, or straight ahead.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Note that you are forbidden from moving directly to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the side or backwards.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Now, please select your destination.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>You got it.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36631), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36632), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Treasure acquired. Well done.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Mira acquired. Well done.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>This is a free space. Nothing special will happen here.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>I get it now. So I just gotta go at it one step at a time.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B[3]>', UNDEF(0x0), "<K>But what's that up ahead?", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>That's a door square. This is a core mechanic of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Grim Garten.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Every door leads to a miniature dungeon with varying', UNDEF(0x0), INT(10), UNDEF(0x0), 'structures.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>As you traverse, you will have to complete missions', UNDEF(0x0), INT(10), UNDEF(0x0), 'that change from door to door.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>That part's the same as the Märchen Garten.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>All right, let's get down to business, you guys.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(900), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), '<KR>Good luck!', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(901), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(900), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36632), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>All righty. The shop and our other services are', UNDEF(0x0), INT(10), UNDEF(0x0), 'officially open for business!', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E[5]#e[4]#M_0#B_0>', UNDEF(0x0), "<KR>We've made some slight changes here and there, so", UNDEF(0x0), INT(10), UNDEF(0x0), "feel free to fiddle around and see what's new.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Sounds good. That case, I'll poke my nose around.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Oh, right. If you got skill stones, you can beef up your', UNDEF(0x0), INT(10), UNDEF(0x0), 'combat techniques. Same drill as before.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>'Cept this time, you don't hafta log in to the Garten", UNDEF(0x0), INT(10), UNDEF(0x0), "whenever you get a hankerin' to do a tune up.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "<KR>You can strengthen 'em anytime, anywhere straight", UNDEF(0x0), INT(10), UNDEF(0x0), "from your Xipha. How's that for convenient?", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Nice. 'Preciate the quality of life change.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>And that about covers it.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>By the way, I'm fixin' to hand over the helm of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'workshop to Altina pretty soon.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>This is the only time you're gettin' support from yours", UNDEF(0x0), INT(10), UNDEF(0x0), 'truly, so burn these last moments in your mind while', UNDEF(0x0), INT(10), UNDEF(0x0), 'ya can!', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Heh. Will do.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36576), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35230), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(35231), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Feels a little weird, seein' you here after we were just", UNDEF(0x0), INT(10), UNDEF(0x0), "chitchattin' in the sanctum a second ago.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<KR>That is an understandable sentiment.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Now, I have two announcements to make. The first', UNDEF(0x0), INT(10), UNDEF(0x0), 'pertains to switching avatars.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>Avatar? Oh, right, the li'l piece we use to move", UNDEF(0x0), INT(10), UNDEF(0x0), 'around on the gameboard.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Correct, as well as those responsible for overseeing', UNDEF(0x0), INT(10), UNDEF(0x0), 'the workshop and the decryption of grimoires.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), '<KR>Even now, you are interfacing with one such avatar,', UNDEF(0x0), INT(10), UNDEF(0x0), 'which utilizes pre-determined patterned responses to', UNDEF(0x0), INT(10), UNDEF(0x0), 'communicate.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B[7]>', UNDEF(0x0), '<KR>Regarding the workshop, its administrators are', UNDEF(0x0), INT(10), UNDEF(0x0), 'Instructor Towa and myself.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), '<KR>Additionally, I manage the grimoire decryptions', UNDEF(0x0), INT(10), UNDEF(0x0), 'together with Lapis.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Should you wish to change who manages which', UNDEF(0x0), INT(10), UNDEF(0x0), 'facility, you are free to do so anytime.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(141), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Got'cha. I'll keep that in mind.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>As for the other announcement...', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>There is a new addition to the Epstein Workshop:', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Grim Arena.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>This will allow you to partake in various combat', UNDEF(0x0), INT(10), UNDEF(0x0), 'challenges, as well as a fishing simulator.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Incidentally, it hosts two other recreational activities', UNDEF(0x0), INT(10), UNDEF(0x0), 'as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B[7]>', UNDEF(0x0), '<KR>There are others more qualified to elucidate you on', UNDEF(0x0), INT(10), UNDEF(0x0), 'that matter, however, so I will turn it over to them.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40222), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(134), UNDEF(0x0), INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<C1>How's it going? Fancy meetin' you here in this virtual", UNDEF(0x0), INT(10), UNDEF(0x0), 'world.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(135), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "<C1>So this is the Grim Garten. Huh. It's got a pretty", UNDEF(0x0), INT(10), UNDEF(0x0), 'mysterious vibe going on.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "<K>Jack? Halle? The heck're you two doin' in this place?", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<C1>We're here on a job, as it turns out.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), '<C1>We were hired to be card dealers in the Grim Arena.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(135), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<C1>For blackjack and poker, specifically. I'll be in charge", UNDEF(0x0), INT(10), UNDEF(0x0), 'of the former, and Jack will be handling the latter.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(135), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<C1>Technically, you'll only be playing against avatars, but", UNDEF(0x0), INT(10), UNDEF(0x0), "if you think they won't kick your butts, well, I got", UNDEF(0x0), INT(10), UNDEF(0x0), 'some bad news for you.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>The foundation's got some weird development", UNDEF(0x0), INT(10), UNDEF(0x0), "priorities. But whatever. I'm game.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), "<C1>I'll be waitin' for ya.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(135), UNDEF(0x0), '<#E[5]#e[4]#M_4#B_0>', UNDEF(0x0), '<C1>Later, Van. Altina.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Thank you very much, you two.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(901), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>To summarize, you're free to play card games in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Grim Garten whenever you like.', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(142), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Okie dokie. I'll keep that in mind, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(33554432), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(35231), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36506), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36633), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36633), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36507), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36634), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36634), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36508), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36635), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36635), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36636), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36636), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36637), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36637), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36510), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36638), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36638), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36540), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36639), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36639), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(305), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(33568), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36640), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36595), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36594), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36593), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36591), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(36590), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(36640), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A new challenge battle has been added to Grim', UNDEF(0x0), INT(10), UNDEF(0x0), 'Arena.</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A new fishing spot has been added to the fishing', UNDEF(0x0), INT(10), UNDEF(0x0), 'simulator.</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The option to <C2>create and enhance weapons with onyx', UNDEF(0x0), INT(10), UNDEF(0x0), 'steel</C> has been added to Equipment/Items/Workshop', UNDEF(0x0), INT(10), UNDEF(0x0), 'menu of the Epstein Workshop.</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions ScriptTutorial

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(36630)])
    JumpWhenFalse("Loc_492", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(0), INT(33554432)])
    CallFunction("chr_reset_flag", [INT(901), INT(1)])
    CallFunction("chr_reset_flag", [INT(900), INT(1)])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Esta é a tela de seleção de área.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Ahh. Então mostra a gente subindo o castelo enquanto', INT(10), 'avançamos pelo Garten.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B[3]>', '<K>Aliás, hã, essa peça... sou eu?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Sim, é o personagem do jogador. Foi fornecido pela', INT(10), 'fundação.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B[7]>', '<KR>Para ser mais exata, é um avatar modelado em você,', INT(10), 'Sr. Arkride.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(900), '<#E_0#M_0#B_0>', "<KR>Ah, e só pra constar, sua classe se chama 'Herói", INT(10), "Acorrentado'. Nome bem legal, né?"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_2#B_0>', '<K>Ugh. Por que tenho a sensação de que cê tá curtindo isso?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(900), '<#E[5]#M_0#B_0>', '<KR>É porque eu tô! ☆'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[9]#M_0#B_0>', '<KR>A propósito, o acesso ao Garten será negado se', INT(10), 'tentar usar um avatar normal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_2#M_0#B_0>', "<KR>Como diz o ditado, 'Em Calvard, faça como os", INT(10), "calvardianos'. Esse é o pré-requisito para conquistar", INT(10), 'este mundo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Bom, se é assim que o jogo funciona, a gente vai ter que', INT(10), 'entrar na dança.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Beleza. Então primeiro, tenho que passar pela porta na', INT(10), 'minha frente, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Sim, por favor.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(0), INT(33554432)])
    CallFunction("chr_set_flag", [INT(901), INT(1)])
    CallFunction("chr_set_flag", [INT(900), INT(1)])
    CallFunction("set_flag", [INT(36630)])
    JUMP('Loc_493')

    Label("Loc_492")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(36631)])
    JumpWhenFalse("Loc_494", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(0), INT(33554432)])
    CallFunction("chr_reset_flag", [INT(901), INT(1)])
    CallFunction("chr_reset_flag", [INT(900), INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_E#M_2#B_0>', '<K>Que lugar é esse...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Este é o tabuleiro do Primeiro Domínio.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B[7]>', '<KR>O jogador pode mover uma casa por turno.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(900), '<#E[1]#M_2#B_0>', '<KR>Há um máximo de três opções de movimento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(900), '<#E_0#M_0#B_0>', '<KR>Cima e direita, cima e esquerda ou direto em frente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_0#B_0>', '<KR>Note que você está proibido de mover diretamente para', INT(10), 'o lado ou para trás.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Agora, por favor, selecione seu destino.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Pode deixar.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("HELP_SHOW", [INT(106), INT(0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(0), INT(33554432)])
    CallFunction("chr_set_flag", [INT(901), INT(1)])
    CallFunction("chr_set_flag", [INT(900), INT(1)])
    CallFunction("set_flag", [INT(36631)])
    JUMP('Loc_493')

    Label("Loc_494")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(36632)])
    JumpWhenFalse("Loc_495", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(0), INT(33554432)])
    CallFunction("chr_reset_flag", [INT(901), INT(1)])
    CallFunction("chr_reset_flag", [INT(900), INT(1)])
    JumpWhenFalse("Loc_496", equal(LoadVar("PARAM_0"), INT(2)))
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Tesouro adquirido. Muito bem.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_497')

    Label("Loc_496")

    JumpWhenFalse("Loc_498", equal(LoadVar("PARAM_0"), INT(3)))
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Mira adquirida. Muito bem.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_497')

    Label("Loc_498")

    JumpWhenFalse("Loc_497", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Este é um espaço livre. Nada de especial acontecerá aqui.'])
    CallFunction("wait_prompt", [])

    Label("Loc_497")

    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Entendi agora. Então só tenho que ir um passo de cada vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B[3]>', '<K>Mas o que é aquilo logo ali?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>É uma casa de porta. É uma mecânica central do', INT(10), 'Grim Garten.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_0#B_0>', '<KR>Cada porta leva a uma masmorra em miniatura com', INT(10), 'estruturas variadas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Ao atravessar, você terá que completar missões', INT(10), 'que mudam de porta em porta.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<K>Essa parte é igual ao Märchen Garten.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Beleza, vamos botar a mão na massa, pessoal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(900), '<#E[5]#M_0#B_0>', '<KR>Boa sorte!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(0), INT(33554432)])
    CallFunction("chr_set_flag", [INT(901), INT(1)])
    CallFunction("chr_set_flag", [INT(900), INT(1)])
    CallFunction("set_flag", [INT(36632)])
    JUMP('Loc_493')

    Label("Loc_495")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(36576)])
    JumpWhenFalse("Loc_499", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(165), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_flag", [INT(165), or1(INT(33554432), INT(2))])
    CallFunction("chr_reset_flag", [INT(165), INT(1)])
    CallFunction("chr_set_flag", [INT(0), INT(33554432)])
    Command("Cmd_text_06", [INT(165), '<#E_0#M_0#B_0>', '<KR>Muito bem. A loja e nossos outros serviços estão', INT(10), 'oficialmente abertos para negócios!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(165), '<#E[5]#e[4]#M_0#B_0>', '<KR>Fizemos algumas pequenas mudanças aqui e ali, então', INT(10), 'sinta-se livre para fuçar e ver o que há de novo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Beleza. Nesse caso, vou dar uma', INT(10), 'olhada por aí.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("HELP_SHOW", [INT(133), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(165), '<#E_0#M_0#B_0>', '<KR>Ah, é mesmo. Se tiver pedras de habilidade, pode melhorar suas', INT(10), 'técnicas de combate. Mesmo esquema de antes.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(165), '<#E_0#M_0#B_0>', '<KR>Só que dessa vez, você não precisa logar no Garten', INT(10), 'sempre que bater a vontade de fazer um ajuste.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(165), '<#E[5]#M_0#B_0>', '<KR>Você pode fortalecê-las a qualquer hora e lugar, direto', INT(10), 'do seu Xipha. Que tal essa conveniência?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Boa. Agradeço pela mudança', INT(10), 'de qualidade de vida.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("HELP_SHOW", [INT(134), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(165), '<#E[1]#M_0#B_0>', '<KR>E é basicamente isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(165), '<#E_0#M_0#B_0>', '<KR>A propósito, estou prestes a passar o comando da', INT(10), 'oficina para a Altina muito em breve.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(165), '<#E_0#M_0#B_0>', '<KR>Esta é a única vez que terá suporte desta que vos fala, ', INT(10), 'então grave esses últimos momentos ', INT(10), 'na memória enquanto pode!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Heh. Pode deixar.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(0), INT(33554432)])
    CallFunction("set_flag", [INT(36576)])
    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    JUMP('Loc_493')

    Label("Loc_499")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(35230)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("flag", [INT(35231)])
    JumpWhenFalse("Loc_500", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(134), '', '', INT(0)])
    CallFunction("chr_create", [INT(135), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_flag", [INT(0), INT(33554432)])
    CallFunction("chr_set_flag", [INT(134), or1(INT(33554432), INT(2))])
    CallFunction("chr_set_flag", [INT(135), or1(INT(33554432), INT(2))])
    CallFunction("chr_reset_flag", [INT(134), INT(1)])
    CallFunction("chr_reset_flag", [INT(135), INT(1)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>É meio estranho te ver aqui depois de a gente ter', INT(10), 'jogado conversa fora no santuário um segundo atrás.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_8#M_A#B_0>', '<KR>É um sentimento compreensível.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Agora, tenho dois anúncios a fazer. O primeiro', INT(10), 'diz respeito à troca de avatares.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Avatar? Ah, certo, a pecinha que usamos para nos', INT(10), 'mover pelo tabuleiro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Correto, bem como os responsáveis por supervisionar', INT(10), 'a oficina e a descriptografia de grimórios.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_A#B_0>', '<KR>Mesmo agora, você está interagindo com um desses avatares,', INT(10), 'que utiliza respostas padronizadas pré-determinadas para', INT(10), 'se comunicar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B[7]>', '<KR>Com relação à oficina, seus administradores são', INT(10), 'a Instrutora Towa e eu.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_A#B_0>', '<KR>Além disso, gerencio as descriptografias de grimórios', INT(10), 'junto com a Lapis.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Caso deseje alterar quem gerencia qual', INT(10), 'instalação, você é livre para fazê-lo a qualquer momento.'])
    CallFunction("wait_prompt", [])
    CallFunction("HELP_SHOW", [INT(141), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Saquei. Vou manter isso em mente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_0#B_0>', '<KR>Quanto ao outro anúncio...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Há uma nova adição à Oficina Epstein:', INT(10), 'a Arena Grim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_0#B_0>', '<KR>Isso permitirá que você participe de vários desafios', INT(10), 'de combate, bem como de um simulador de pesca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E[1]#M_0#B_0>', '<KR>A propósito, ela hospeda duas outras atividades recreativas', INT(10), 'também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B[7]>', '<KR>Há outros mais qualificados para elucidá-lo sobre', INT(10), 'esse assunto, no entanto, então passarei a palavra a eles.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40222), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_open_phone_cutin", [INT(1), INT(1), INT(134), INT(135), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(134), '<#E_0#M_4#B_0>', '<C1>Como vai? Que coincidência te encontrar aqui neste mundo', INT(10), 'virtual.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(135), '<#E_8#M_A#B_0>', '<C1>Então este é o Grim Garten. Hmm. Tem uma vibe bem', INT(10), 'misteriosa rolando.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_E#M_2#B_0>', '<K>Jack? Halle? Que diabos vocês dois tão fazendo neste lugar?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(134), '<#E_0#M_4#B_0>', '<C1>Estamos aqui a trabalho, no fim das contas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(134), '<#E_0#M_4#B_0>', '<C1>Fomos contratados para ser crupiês na Arena Grim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(135), '<#E_0#M_4#B_0>', '<C1>Para blackjack e pôquer, especificamente. Eu ficarei encarregada', INT(10), 'do primeiro, e o Jack cuidará do último.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(135), '<#E_0#M_4#B_0>', '<C1>Tecnicamente, vocês só jogarão contra avatares, mas', INT(10), 'se acham que eles não vão chutar suas bundas, bem, tenho', INT(10), 'más notícias pra vocês.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>A fundação tem umas prioridades de desenvolvimento', INT(10), 'bizonhas. Mas tanto faz. Tô dentro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(134), '<#E[1]#M_4#B_0>', '<C1>Estarei esperando por você.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(135), '<#E[5]#e[4]#M_4#B_0>', '<C1>Até mais, Van. Altina.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Muito obrigada a vocês dois.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(901), '<#E_0#M_A#B_0>', '<KR>Para resumir, vocês estão livres para jogar cartas no', INT(10), 'Grim Garten sempre que quiserem.'])
    CallFunction("wait_prompt", [])
    CallFunction("HELP_SHOW", [INT(142), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Falou. Vou manter isso em mente também.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(0), INT(33554432)])
    CallFunction("chr_release", [INT(134)])
    CallFunction("chr_release", [INT(135)])
    CallFunction("set_flag", [INT(35231)])
    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    JUMP('Loc_493')

    Label("Loc_500")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36506)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36633)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_501", or2(TopVar("VAR_4"), LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36633)])

    Label("Loc_501")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36507)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36634)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_502", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    JumpWhenFalse("Loc_502", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36634)])

    Label("Loc_502")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36508)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36635)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_503", or2(TopVar("VAR_4"), LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36635)])

    Label("Loc_503")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36509)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36636)])
    JumpWhenFalse("Loc_504", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("set_flag", [INT(36636)])

    Label("Loc_504")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36509)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36637)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_505", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36594)])
    JumpWhenFalse("Loc_505", isfalse(LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36637)])

    Label("Loc_505")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36510)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36638)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_506", or2(TopVar("VAR_4"), LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36638)])

    Label("Loc_506")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(36540)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36639)])
    JumpWhenFalse("Loc_507", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("set_flag", [INT(36639)])
    CallFunction("flag", [INT(305)])
    JumpWhenFalse("Loc_507", LoadResult(0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_507")

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_4", LoadResult(0))
    CallFunction("flag", [INT(33568)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36640)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(36595)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36594)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36593)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36592)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36591)])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), LoadResult(0)))
    CallFunction("flag", [INT(36590)])
    JumpWhenFalse("Loc_508", or2(TopVar("VAR_4"), LoadResult(0)))
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("set_flag", [INT(36640)])

    Label("Loc_508")

    JumpWhenFalse("Loc_509", LoadVar("VAR_1"))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_08", [INT(65535), '<C1>Uma nova batalha de desafio foi adicionada à Arena', INT(10), 'Grim.</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_509")

    JumpWhenFalse("Loc_510", LoadVar("VAR_2"))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_08", [INT(65535), '<C1>Um novo ponto de pesca foi adicionado ao simulador', INT(10), 'de pesca.</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_510")

    JumpWhenFalse("Loc_511", LoadVar("VAR_3"))
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_08", [INT(65535), '<C1>A opção de <C2>criar e aprimorar armas com aço', INT(10), 'de ônix</C> foi adicionada ao menu Equipamentos/Itens/Oficina', INT(10), 'da Oficina Epstein.</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_511")

    POP(12)

    Label("Loc_493")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190e6
    set_current_function("BattleDemoEnd")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(59), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis_9999_demo', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1020), UNDEF(0x0), INT(540), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(463), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(34), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(59), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions BattleDemoEnd

    CallFunction("set_flag", [INT(59)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("ui_open_cinema_frame", [])
    CallFunction("sound_stop_bgm", [FLOAT(1.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("portrait_create", [INT(0), 'svis_9999_demo', INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    CallFunction("end_async", [])
    CallFunction("portrait_show", [INT(0)])
    CallFunction("portrait_set_alpha", [INT(0), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("portrait_set_pos", [INT(0), INT(1020), INT(540), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_bgm", [INT(463), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(44853))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("Cmd_sound_22", [INT(65535), LoadVar("VAR_0")])
    CallFunction("sound_wait_voice", [INT(65535), LoadVar("VAR_0")])
    CallFunction("wait", [INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(-1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("rand", [INT(0), INT(100)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_512", loweroreq(LoadVar("VAR_2"), INT(20)))
    AssignVar("VAR_3", INT(44858))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_513')

    Label("Loc_512")

    JumpWhenFalse("Loc_514", loweroreq(LoadVar("VAR_2"), INT(40)))
    AssignVar("VAR_3", INT(44861))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_513')

    Label("Loc_514")

    JumpWhenFalse("Loc_515", loweroreq(LoadVar("VAR_2"), INT(60)))
    AssignVar("VAR_3", INT(44864))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_513')

    Label("Loc_515")

    JumpWhenFalse("Loc_516", loweroreq(LoadVar("VAR_2"), INT(80)))
    AssignVar("VAR_3", INT(44870))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JUMP('Loc_513')

    Label("Loc_516")

    AssignVar("VAR_3", INT(44873))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_513")

    Command("Cmd_sound_22", [INT(65535), LoadVar("VAR_1")])
    CallFunction("sound_wait_voice", [INT(65535), LoadVar("VAR_1")])
    CallFunction("wait", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_hide", [INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("reset_flag", [INT(59)])
    CallFunction("game_return_to_title", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()

    compile()

script()