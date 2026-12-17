# ACE release reference catalogue

Reference v1.76.4751. Extracted from upstream source; not an executable command allowlist. Defaults are source declarations, not effective runtime values. Strings containing commas may be truncated by extraction; consult source. Command entries are static attribute matches, not guaranteed complete or implemented; runtime mods can alter registration.

## Shard property declarations

Source: https://github.com/ACEmulator/ACE/blob/v1.76.4751/Source/ACE.Server/Managers/PropertyManager.cs (blob bf8f54713239a6afc2145251087a47b9d3510cf4).

| Key | Type | Declared default (lexical) |
|---|---|---|
| account_login_boots_in_use | bool | true |
| advanced_combat_pets | bool | false |
| advocate_fane_auto_bestow | bool | false |
| aetheria_heal_color | bool | false |
| allow_combat_mode_crafting | bool | false |
| allow_door_hold | bool | true |
| allow_fast_chug | bool | true |
| allow_jump_loot | bool | true |
| allow_negative_dispel_resist | bool | true |
| allow_negative_rating_curve | bool | true |
| allow_pkl_bump | bool | true |
| allow_summoning_killtask_multicredit | bool | true |
| assess_creature_mod | bool | false |
| attribute_augmentation_safety_cap | bool | true |
| chat_disable_general | bool | false |
| chat_disable_lfg | bool | false |
| chat_disable_olthoi | bool | false |
| chat_disable_roleplay | bool | false |
| chat_disable_trade | bool | false |
| chat_echo_only | bool | false |
| chat_echo_reject | bool | false |
| chat_inform_reject | bool | true |
| chat_log_abuse | bool | false |
| chat_log_admin | bool | false |
| chat_log_advocate | bool | false |
| chat_log_allegiance | bool | false |
| chat_log_audit | bool | true |
| chat_log_debug | bool | false |
| chat_log_fellow | bool | false |
| chat_log_general | bool | false |
| chat_log_global | bool | false |
| chat_log_help | bool | false |
| chat_log_lfg | bool | false |
| chat_log_olthoi | bool | false |
| chat_log_qa | bool | false |
| chat_log_roleplay | bool | false |
| chat_log_sentinel | bool | false |
| chat_log_society | bool | false |
| chat_log_trade | bool | false |
| chat_log_townchans | bool | false |
| chat_requires_account_15days | bool | false |
| chess_enabled | bool | true |
| use_cloak_proc_custom_scale | bool | false |
| client_movement_formula | bool | false |
| container_opener_name | bool | false |
| corpse_decay_tick_logging | bool | false |
| corpse_destroy_pyreals | bool | true |
| craft_exact_msg | bool | false |
| creature_name_check | bool | true |
| creatures_drop_createlist_wield | bool | false |
| fastbuff | bool | true |
| fellow_busy_no_recruit | bool | true |
| fellow_kt_killer | bool | true |
| fellow_kt_landblock | bool | false |
| fellow_quest_bonus | bool | false |
| fix_chest_missing_inventory_window | bool | false |
| gateway_ties_summonable | bool | true |
| gearknight_core_plating | bool | true |
| house_15day_account | bool | true |
| house_30day_cooldown | bool | true |
| house_hook_limit | bool | true |
| house_hookgroup_limit | bool | true |
| house_per_char | bool | false |
| house_purchase_requirements | bool | true |
| house_rent_enabled | bool | true |
| iou_trades | bool | false |
| item_dispel | bool | false |
| lifestone_broadcast_death | bool | true |
| loot_quality_mod | bool | true |
| npc_hairstyle_fullrange | bool | false |
| offline_xp_passup_limit | bool | true |
| olthoi_play_disabled | bool | false |
| override_encounter_spawn_rates | bool | false |
| permit_corpse_all | bool | false |
| persist_movement | bool | false |
| pet_stow_replace | bool | false |
| player_config_command | bool | false |
| player_receive_immediate_save | bool | false |
| pk_server | bool | false |
| pk_server_safe_training_academy | bool | false |
| pkl_server | bool | false |
| quest_info_enabled | bool | false |
| rares_real_time | bool | true |
| rares_real_time_v2 | bool | false |
| runrate_add_hooks | bool | false |
| reportbug_enabled | bool | false |
| require_spell_comps | bool | true |
| safe_spell_comps | bool | false |
| salvage_handle_overages | bool | false |
| show_ammo_buff | bool | false |
| show_aura_buff | bool | false |
| show_dat_warning | bool | false |
| show_dot_messages | bool | false |
| show_first_login_gift | bool | false |
| show_mana_conv_bonus_0 | bool | true |
| smite_uses_takedamage | bool | false |
| spellcast_recoil_queue | bool | false |
| spell_projectile_ethereal | bool | false |
| suicide_instant_death | bool | false |
| taboo_table | bool | true |
| tailoring_intermediate_uieffects | bool | false |
| trajectory_alt_solver | bool | false |
| universal_masteries | bool | true |
| unlimited_sequence_gaps | bool | false |
| use_generator_rotation_offset | bool | true |
| use_portal_max_level_requirement | bool | true |
| use_turbine_chat | bool | true |
| use_wield_requirements | bool | true |
| version_info_enabled | bool | false |
| vendor_shop_uses_generator | bool | false |
| world_closed | bool | false |
| char_delete_time | long | 3600 |
| chat_requires_account_time_seconds | long | 0 |
| chat_requires_player_age | long | 0 |
| chat_requires_player_level | long | 0 |
| corpse_spam_limit | long | 15 |
| default_subscription_level | long | 1 |
| fellowship_even_share_level | long | 50 |
| mansion_min_rank | long | 6 |
| max_chars_per_account | long | 11 |
| pk_timer | long | 20 |
| player_save_interval | long | 300 |
| rares_max_days_between | long | 45 |
| rares_max_seconds_between | long | 5256000 |
| summoning_killtask_multicredit_cap | long | 2 |
| teleport_visibility_fix | long | 0 |
| cantrip_drop_rate | double | 1.0 |
| cloak_cooldown_seconds | double | 5.0 |
| cloak_max_proc_base | double | 0.25 |
| cloak_max_proc_damage_percentage | double | 0.30 |
| cloak_min_proc | double | 0 |
| minor_cantrip_drop_rate | double | 1.0 |
| major_cantrip_drop_rate | double | 1.0 |
| epic_cantrip_drop_rate | double | 1.0 |
| legendary_cantrip_drop_rate | double | 1.0 |
| advocate_fane_auto_bestow_level | double | 1 |
| aetheria_drop_rate | double | 1.0 |
| chess_ai_start_time | double | -1.0 |
| encounter_delay | double | 1800 |
| encounter_regen_interval | double | 600 |
| fast_missile_modifier | double | 1.2 |
| ignore_magic_armor_pvp_scalar | double | 1.0 |
| ignore_magic_resist_pvp_scalar | double | 1.0 |
| luminance_modifier | double | 1.0 |
| melee_max_angle | double | 0.0 |
| mob_awareness_range | double | 1.0 |
| pk_new_character_grace_period | double | 300 |
| pk_respite_timer | double | 300 |
| quest_lum_modifier | double | 1.0 |
| quest_mindelta_rate | double | 1.0 |
| quest_xp_modifier | double | 1.0 |
| rare_drop_rate_percent | double | 0.04 |
| spellcast_max_angle | double | 20.0 |
| trophy_drop_rate | double | 1.0 |
| unlocker_window | double | 10.0 |
| vendor_unique_rot_time | double | 300 |
| vitae_penalty | double | 0.05 |
| vitae_penalty_max | double | 0.40 |
| void_pvp_modifier | double | 0.5 |
| xp_modifier | double | 1.0 |
| content_folder | string | "Content" |
| dat_older_warning_msg | string | "Your DAT files are incomplete.\nThis server does not support dynamic DAT updating at this time.\nPlease visit https://emulator.ac/how-to-play to download the complete DAT files." |
| dat_newer_warning_msg | string | "Your DAT files are newer than expected.\nPlease visit https://emulator.ac/how-to-play to download the correct DAT files." |
| popup_header | string | "Welcome to Asheron's Call!" |
| popup_welcome | string | "To begin your training |
| popup_welcome_olthoi | string | "Welcome to the Olthoi hive! Be sure to talk to the Olthoi Queen to receive the Olthoi protections granted by the energies of the hive." |
| popup_motd | string | "" |
| server_motd | string | "" |

## Command declarations

| Command | Access | Flags | Minimum arguments | Source |
|---|---|---|---|---|
| acehelp | Player | CommandHandlerFlag.None | 0 | HelpCommands.cs |
| acecommands | Player | CommandHandlerFlag.None | 0 | HelpCommands.cs |
| accountcreate | Admin | CommandHandlerFlag.None | 2 | AccountCommands.cs |
| accountget | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | AccountCommands.cs |
| set-accountaccess | Admin | CommandHandlerFlag.None | 1 | AccountCommands.cs |
| set-accountpassword | Admin | CommandHandlerFlag.None | 2 | AccountCommands.cs |
| passwd | Player | CommandHandlerFlag.RequiresWorld | 2 | AccountCommands.cs |
| version | Admin | CommandHandlerFlag.ConsoleInvoke | 0 | ConsoleCommands.cs |
| exit | Admin | CommandHandlerFlag.ConsoleInvoke | 0 | ConsoleCommands.cs |
| cell-export | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | ConsoleCommands.cs |
| portal-export | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | ConsoleCommands.cs |
| highres-export | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | ConsoleCommands.cs |
| language-export | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | ConsoleCommands.cs |
| wave-export | Admin | CommandHandlerFlag.ConsoleInvoke | 0 | ConsoleCommands.cs |
| image-export | Admin | CommandHandlerFlag.ConsoleInvoke | 0 | ConsoleCommands.cs |
| commandname | Admin | CommandHandlerFlag.RequiresWorld | 0 | AdminShardCommands.cs |
| cancel-shutdown | Admin | CommandHandlerFlag.None | 0 | AdminShardCommands.cs |
| set-shutdown-interval | Admin | CommandHandlerFlag.None | 1 | AdminShardCommands.cs |
| stop-now | Admin | CommandHandlerFlag.None | -1 | AdminShardCommands.cs |
| shutdown | Admin | CommandHandlerFlag.None | 0 | AdminShardCommands.cs |
| world | Admin | CommandHandlerFlag.None | 0 | AdminShardCommands.cs |
| pop | Player | CommandHandlerFlag.None | 0 | PlayerCommands.cs |
| house-select | Player | CommandHandlerFlag.RequiresWorld | 1 | PlayerCommands.cs |
| config | Player | CommandHandlerFlag.RequiresWorld | 1 | PlayerCommands.cs |
| reportbug | Player | CommandHandlerFlag.RequiresWorld | 2 | PlayerCommands.cs |
| cloak | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | SentinelCommands.cs |
| neversaydie | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | SentinelCommands.cs |
| portal_bypass | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | SentinelCommands.cs |
| fellowbuff | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | SentinelCommands.cs |
| buff | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | SentinelCommands.cs |
| run | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | SentinelCommands.cs |
| boot | Sentinel | CommandHandlerFlag.None | 2 | SentinelCommands.cs |
| ban | Sentinel | CommandHandlerFlag.None | 4 | SentinelCommands.cs |
| unban | Sentinel | CommandHandlerFlag.None | 1 | SentinelCommands.cs |
| banlist | Sentinel | CommandHandlerFlag.None | 0 | SentinelCommands.cs |
| deaf | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | SentinelCommands.cs |
| deaf | Sentinel | CommandHandlerFlag.RequiresWorld | 2 | SentinelCommands.cs |
| attackable | Advocate | CommandHandlerFlag.RequiresWorld | 1 | AdvocateCommands.cs |
| bestow | Advocate | CommandHandlerFlag.RequiresWorld | 2 | AdvocateCommands.cs |
| remove | Advocate | CommandHandlerFlag.RequiresWorld | 1 | AdvocateCommands.cs |
| tele | Advocate | CommandHandlerFlag.RequiresWorld | 1 | AdvocateCommands.cs |
| allstats | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| serverstatus | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| serverperformance | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| landblockperformance | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| landblockstats | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| lbgroupstats | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| gcstatus | Advocate | CommandHandlerFlag.None | 0 | AdminStatCommands.cs |
| databasequeueinfo | Developer | CommandHandlerFlag.None | 0 | DeveloperDatabaseCommands.cs |
| databaseperftest | Developer | CommandHandlerFlag.None | 0 | DeveloperDatabaseCommands.cs |
| database-shard-cache-pbrt | Developer | CommandHandlerFlag.None | 0 | DeveloperDatabaseCommands.cs |
| database-shard-cache-npbrt | Developer | CommandHandlerFlag.None | 0 | DeveloperDatabaseCommands.cs |
| set-characteraccess | Admin | CommandHandlerFlag.None | 1 | CharacterCommands.cs |
| deletecharacter | Admin | CommandHandlerFlag.None | 1 | CharacterCommands.cs |
| testlootgen | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | DeveloperLootCommands.cs |
| testlootgencorpse | Admin | CommandHandlerFlag.ConsoleInvoke | 1 | DeveloperLootCommands.cs |
| commandname | Admin | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| adminvision | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| adminui | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| delete | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| draw | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| finger | Sentinel | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| freeze | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| unfreeze | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| gag | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| ungag | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| home | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| mrt | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| limbo | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| myiid | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| myserver | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| pk | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| querypluginlist | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| queryplugin | Envoy | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| repeat | Sentinel | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| regen | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| save | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| serverlist | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| snoop | Envoy | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| smite | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| teleto | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| teletome | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| telereturn | Sentinel | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| teleallto | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| telepoi | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| teleloc | Developer | CommandHandlerFlag.RequiresWorld | 4 | AdminCommands.cs |
| time | Envoy | CommandHandlerFlag.None | 0 | AdminCommands.cs |
| trophies | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| unlock | Envoy | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| gamecast | Envoy | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| addspell | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| removespell | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| adminhouse | Admin | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| bornagain | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| copychar | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| create | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| createliveops | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| createnamed | Developer | CommandHandlerFlag.RequiresWorld | 3 | AdminCommands.cs |
| ci | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| crack | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| deathxp | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| de_n | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| direct_emote_name | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| de_s | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| direct_emote_select | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| dispel | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| event | Developer | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| fumble | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| god | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| ungod | Sentinel | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| magic god | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| modifyvital | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| modifyskill | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| modifyattr | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| heal | Envoy | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| housekeep | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| idlist | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| gamecastlocalemote | Developer | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| location | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| morph | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| qst | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| raise | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| rename | Envoy | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| setadvclass | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| spendxp | Developer | CommandHandlerFlag.RequiresWorld | 2 | AdminCommands.cs |
| trainskill | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| reloadsysmsg | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| gamecastlocal | Developer | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| userlimit | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| watchmen | Admin | CommandHandlerFlag.None | 0 | AdminCommands.cs |
| gamecastemote | Developer | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| we | Developer | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| dumpattackers | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| knownobjs | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| lbinterval | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| lbthresh | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| radar | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| rares dump | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| stormnumstormed | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| stormthresh | Admin | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| showprops | Admin | CommandHandlerFlag.None | 0 | AdminCommands.cs |
| modifybool | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| fetchbool | Admin | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| modifylong | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| fetchlong | Admin | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| modifydouble | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| fetchdouble | Admin | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| modifystring | Admin | CommandHandlerFlag.None | 2 | AdminCommands.cs |
| fetchstring | Admin | CommandHandlerFlag.None | 1 | AdminCommands.cs |
| modifypropertydesc | Admin | CommandHandlerFlag.None | 3 | AdminCommands.cs |
| cm | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| cisalvage | Developer | CommandHandlerFlag.RequiresWorld | 1 | AdminCommands.cs |
| setlbenviron | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| setglobalenviron | Developer | CommandHandlerFlag.RequiresWorld | 0 | AdminCommands.cs |
| nudge | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| fixbusy | Player | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| playsound | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| effect | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| chatdump | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| animation | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| movement | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| MoveTo | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| listplayers | Developer | CommandHandlerFlag.None | 0 | DeveloperCommands.cs |
| echoflags | Developer | CommandHandlerFlag.None | 2 | DeveloperCommands.cs |
| setcoin | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| telexyz | Developer | CommandHandlerFlag.RequiresWorld | 8 | DeveloperCommands.cs |
| teletype | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| listpositions | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| setposition | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| addtitle | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| grantxp | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| grantluminance | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| grantitemxp | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| spendallxp | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| setvital | Developer | CommandHandlerFlag.RequiresWorld | 2 | DeveloperCommands.cs |
| sethealth | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| weapons | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| inv | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| splits | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| comps | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| food | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| currency | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| cirand | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| addallspells | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| getspellformula | Developer | CommandHandlerFlag.ConsoleInvoke | 0 | DeveloperCommands.cs |
| getallspellformula | Developer | CommandHandlerFlag.ConsoleInvoke | 0 | DeveloperCommands.cs |
| readdat | Developer | CommandHandlerFlag.ConsoleInvoke | 0 | DeveloperCommands.cs |
| contract | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| turnto | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| debugmove | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| showstats | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| givemana | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| dist | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| teledist | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| knownobjs | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| visibleobjs | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| knownplayers | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| visibleplayers | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| visibletargets | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| retaliatetargets | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| destructionqueue | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| debugemote | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| myloc | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| getproperty | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| setproperty | Developer | CommandHandlerFlag.RequiresWorld | 2 | DeveloperCommands.cs |
| setpurchasetime | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| debugdamage | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| enable-aetheria | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| teledungeon | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| clearphysicscaches | Developer | CommandHandlerFlag.None | 0 | DeveloperCommands.cs |
| forcegc | Developer | CommandHandlerFlag.None | 0 | DeveloperCommands.cs |
| forcegc2 | Developer | CommandHandlerFlag.None | 0 | DeveloperCommands.cs |
| auditobjectmaint | Developer | CommandHandlerFlag.None | 0 | DeveloperCommands.cs |
| lootgen | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| ciloot | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| makeiou | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| testdeathitems | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| requirecomps | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| safecomps | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| additemspell | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| removeitemspell | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| generatordump | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| pscript | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| testaim | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| faction | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| tiermobs | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| delevel | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| monsterspell | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| trywield | Developer | CommandHandlerFlag.RequiresWorld | 2 | DeveloperCommands.cs |
| show-wielded-treasure | Developer | CommandHandlerFlag.None | 1 | DeveloperCommands.cs |
| ciaetheria | Developer | CommandHandlerFlag.RequiresWorld | 4 | DeveloperCommands.cs |
| vendordump | Developer | CommandHandlerFlag.RequiresWorld | 0 | DeveloperCommands.cs |
| castspell | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| usewith | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| portalstorm | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperCommands.cs |
| fix-biota-emote-delay | Admin | CommandHandlerFlag.ConsoleInvoke | 0 | DeveloperFixCommands.cs |
| import-json | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| import-sql-folders | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| import-sql | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| createinst | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperContentCommands.cs |
| addenc | Developer | CommandHandlerFlag.RequiresWorld | 1 | DeveloperContentCommands.cs |
| export-json-folders | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| export-json | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| export-sql-folders | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| export-sql | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| nudge | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| rotate | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| rotate-x | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| rotate-y | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| rotate-z | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| vloc2loc | Developer | CommandHandlerFlag.None | 1 | DeveloperContentCommands.cs |
| mod | Developer | CommandHandlerFlag.None | -1 | ModCommands.cs |

## Source blobs

- Source/ACE.Server/Command/Handlers/HelpCommands.cs — 7af9a3f25a2e313bb8c9cc72afe3910796f9e777
- Source/ACE.Server/Command/Handlers/AccountCommands.cs — 9842e3bf5ee0a5b8cddbf5705acefee0ee338e13
- Source/ACE.Server/Command/Handlers/ConsoleCommands.cs — 5db80e687291fd2729aaa0635a0ce3adcd28abb3
- Source/ACE.Server/Command/Handlers/AdminShardCommands.cs — cafa5ab8ddde0ce1474ee53ad1ce175463f7c67c
- Source/ACE.Server/Command/Handlers/PlayerCommands.cs — 9ff72666491ca689529736b3d32b523251db96a6
- Source/ACE.Server/Command/Handlers/SentinelCommands.cs — 6f9a0f16994ef49269f98c8c5e5a5bee39e9d199
- Source/ACE.Server/Command/Handlers/AdvocateCommands.cs — 3b166c9923aa6c902c0c8cc48ea9a2fe94e4b972
- Source/ACE.Server/Command/Handlers/AdminStatCommands.cs — 9283f414bcb85aa6398191aaa9df56f65beaf607
- Source/ACE.Server/Command/Handlers/DeveloperDatabaseCommands.cs — b9f8c83e9cd7b25fa2595133dca42d5911c16d9b
- Source/ACE.Server/Command/Handlers/CharacterCommands.cs — 7131bed78ab66eb74f599f5354a3f10fb399cf7b
- Source/ACE.Server/Command/Handlers/DeveloperLootCommands.cs — c1a6ff2133e67f0e50a00b6a05f2b4a06ff5a8a1
- Source/ACE.Server/Command/Handlers/AdminCommands.cs — 2e6788099e938dcfc7065f8f5ba1cebf349f9436
- Source/ACE.Server/Command/Handlers/DeveloperCommands.cs — cd01d447aed4884352328aa08df7685b6aeeb701
- Source/ACE.Server/Command/Handlers/DeveloperFixCommands.cs — 710ea4451dc205164a17af3573a7e5b9bcf3870d
- Source/ACE.Server/Command/Handlers/DeveloperContentCommands.cs — b57dcb0fa1f3790f5f682c382d6607282e32d924
- Source/ACE.Server/Mods/ModCommands.cs — 42e8c1012505caa6d8420de7cae5214f7bc524a1

Unretrieved handler files: 
