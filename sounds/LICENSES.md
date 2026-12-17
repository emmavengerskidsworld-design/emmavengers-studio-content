# Online Sound FX - licences and provenance

Served from sounds/catalog.json + sounds/audio/<id>.m4a. **Every Freesound sound is CC0 1.0** (public-domain dedication): free for commercial use in monetised videos and in the Emmavengers Studio app, no attribution required. We still credit every source below.

Rules: individual Freesound recordings only, licence read per sound from Freesound (http://creativecommons.org/publicdomain/zero/1.0/), rated >= 4.0 with >= 3 votes. Excluded: CC BY / BY-SA / NC / Sampling+, Pixabay, Mixkit, AI-generated and synthetic test tones, and every recording already bundled in the app (the 50 ce_* Creator Essentials sounds). At most 3 sounds per uploader across app + online, 2 per uploader per category, 1 per Freesound pack per category (2 overall), so no repetitive packs.


Library change (2026-12-14): Wolf Whistle (Freesound 241258), Slot Machine Payout (361346) and Lasso Spin (719638, batch 2, uploader zapsplat.com) were taken out and Cuckoo Clock (371784, Iamgiorgio, cartoon), Coin Bag Shake (565700, ralph.whitehead, game) and Rope Whoosh (875462, IENBA, whoosh) were added. Update 2026-12-15 (Emmanuel): Emmavengers Studio is a general video editor, so it carries no content restrictions. Wolf Whistle and Slot Machine Payout are back in the library, and the three added sounds stay. Lasso Spin stays out because its uploader zapsplat.com is on the blocked-uploader list (a licensing rule, not a content rule); 719638 stays under "banned" in tools/sounds/used.json. Online library: 306 sounds (50 bundled + 306 = 356); catalog version 4.

QA (tools/sounds/): silence trimmed, 5 ms fades, -16 LUFS max momentary (ambience -20 LUFS integrated, 6 s), true peak <= -1 dBTP, AAC 96 kbps mono 48 kHz; rejected automatically if too quiet, clipping, out of range or a near-pure tone; a duplicate check compares every file with every other file (bundled + online: SHA-256 and spectrum / loudness-envelope / duration similarity).

## Emmavengers Originals (Suno) - owned by Emmavengers, not CC0

Category "originals", added 2026-12-15 with Emmanuel's approval (catalog version 5). These are **Emmavengers originals made with Suno Pro**: generated in Suno on Emmanuel's own Suno Pro (paid) account, downloaded by him through Suno, and owned by Emmavengers. Under Suno's Terms of Service (effective 3 September 2026, https://suno.com/terms) the rights to output made and downloaded on a paid plan are assigned to the subscriber, including commercial use. They are **not** Freesound recordings and **not** CC0, so they carry the licence value "Emmavengers-Original", source "Suno". They are listed under "originals" in tools/sounds/used.json and are outside the Freesound rules above (CC0 only, no AI-generated content, uploader and pack caps, Freesound ID ledger): the weekly Freesound pipeline skips them in the ledger rebuild and the library audit and never flags them.

Source file: "Cinematic Stingers" (Suno, created 2026-12-15 07:39 Dubai time), Drive folder "Emmavengers Originals - Suno drops". Suno wrote one continuous orchestral piece (1:47.96); the five sounds below are cut from it, downmixed to mono and encoded like the rest of the library (AAC 96 kbps mono 48 kHz, max momentary -16 LUFS, true peak <= -1 dBTP, short fades).

| ID | Name | Category | Licence | Source | Owner | Cut from source | File |
|---|---|---|---|---|---|---|---|
| ol_emmavengers_logo_sting | Emmavengers Logo Sting | originals | Emmavengers-Original | Suno (Pro account, downloaded via Suno) | Emmavengers | 0.08-3.97 s (opening) | audio/ol_emmavengers_logo_sting.m4a |
| ol_orchestral_theme_phrase | Orchestral Theme Phrase | originals | Emmavengers-Original | Suno (Pro account, downloaded via Suno) | Emmavengers | 7.90-11.78 s | audio/ol_orchestral_theme_phrase.m4a |
| ol_bright_orchestral_phrase | Bright Orchestral Phrase | originals | Emmavengers-Original | Suno (Pro account, downloaded via Suno) | Emmavengers | 17.42-21.00 s | audio/ol_bright_orchestral_phrase.m4a |
| ol_minor_orchestral_phrase | Minor Orchestral Phrase | originals | Emmavengers-Original | Suno (Pro account, downloaded via Suno) | Emmavengers | 26.95-30.60 s | audio/ol_minor_orchestral_phrase.m4a |
| ol_heroic_outro_finale | Heroic Outro Finale | originals | Emmavengers-Original | Suno (Pro account, downloaded via Suno) | Emmavengers | 101.20-106.60 s (final chord and ending) | audio/ol_heroic_outro_finale.m4a |

Online library: 311 sounds (306 Freesound CC0 + 5 Emmavengers Originals); with the 50 bundled sounds, 361 in total.


| ID | Name | Category | Licence | Freesound ID | Author | Original title | URL |
|---|---|---|---|---|---|---|---|
| ol_arrow_thwack | Arrow Thwack | whoosh | CC0-1.0 | 205938 | Twisted_Euphoria | Arrow Impact | https://freesound.org/people/Twisted_Euphoria/sounds/205938/ |
| ol_bamboo_stick_whoosh | Bamboo Stick Whoosh | whoosh | CC0-1.0 | 422513 | Nightflame | Swinging staff whoosh (strong) 04.wav | https://freesound.org/people/Nightflame/sounds/422513/ |
| ol_bamboo_whip | Bamboo Whip | whoosh | CC0-1.0 | 191766 | UnderlinedDesigns | Bamboo Whip Sound Effect | https://freesound.org/people/UnderlinedDesigns/sounds/191766/ |
| ol_bat_swoosh | Bat Swoosh | whoosh | CC0-1.0 | 766542 | MrGungus | bat swoosh | https://freesound.org/people/MrGungus/sounds/766542/ |
| ol_book_close | Book Close | whoosh | CC0-1.0 | 195795 | ondondvo | Closing book | https://freesound.org/people/ondondvo/sounds/195795/ |
| ol_broom_sweep | Broom Sweep | whoosh | CC0-1.0 | 154376 | semccab | broom sweep.wav | https://freesound.org/people/semccab/sounds/154376/ |
| ol_card_slide | Card Slide | whoosh | CC0-1.0 | 571581 | el_boss | Playing Card Slide Right | https://freesound.org/people/el_boss/sounds/571581/ |
| ol_curtain_pull | Curtain Pull | whoosh | CC0-1.0 | 51137 | RutgerMuller | Curtains Opening or Closing.wav | https://freesound.org/people/RutgerMuller/sounds/51137/ |
| ol_digital_glitch | Digital Glitch | whoosh | CC0-1.0 | 332711 | AmicaSys | Glitch | https://freesound.org/people/AmicaSys/sounds/332711/ |
| ol_fabric_flap | Fabric Flap | whoosh | CC0-1.0 | 389170 | akennedybrewer | Fabric Flap.wav | https://freesound.org/people/akennedybrewer/sounds/389170/ |
| ol_flag_flap | Flag Flap | whoosh | CC0-1.0 | 244976 | ani_music | Wing Flap (Flag Flapping) 4a | https://freesound.org/people/ani_music/sounds/244976/ |
| ol_folding_fan_close | Folding Fan Close | whoosh | CC0-1.0 | 805398 | nahkd123 | Folding Fan - Closing | https://freesound.org/people/nahkd123/sounds/805398/ |
| ol_funky_swoosh | Funky Swoosh | whoosh | CC0-1.0 | 169867 | Halgrimm | swoosh | https://freesound.org/people/Halgrimm/sounds/169867/ |
| ol_golf_swing | Golf Swing | whoosh | CC0-1.0 | 540142 | aidansamuel | Golf Swing Swoosh.wav | https://freesound.org/people/aidansamuel/sounds/540142/ |
| ol_hand_swipe | Hand Swipe | whoosh | CC0-1.0 | 515625 | mrickey13 | Throw/Swipe | https://freesound.org/people/mrickey13/sounds/515625/ |
| ol_heavy_whoosh | Heavy Whoosh | whoosh | CC0-1.0 | 234547 | Electroviolence | Big Swoosh | https://freesound.org/people/Electroviolence/sounds/234547/ |
| ol_helicopter_pass | Helicopter Pass | whoosh | CC0-1.0 | 154926 | kerouac21 | London Exterior  helicopter passes overhead.mp3 | https://freesound.org/people/kerouac21/sounds/154926/ |
| ol_iron_whoosh | Iron Whoosh | whoosh | CC0-1.0 | 443466 | squidge316 | iron whoosh | https://freesound.org/people/squidge316/sounds/443466/ |
| ol_jet_flyby | Jet Flyby | whoosh | CC0-1.0 | 515245 | SylvesterTheTalkingCat | A10_Jet_Flyby_fire.mp3 | https://freesound.org/people/SylvesterTheTalkingCat/sounds/515245/ |
| ol_light_swoosh | Light Swoosh | whoosh | CC0-1.0 | 349698 | Mikes-MultiMedia | light slow swoosh.mp3 | https://freesound.org/people/Mikes-MultiMedia/sounds/349698/ |
| ol_long_swish | Long Swish | whoosh | CC0-1.0 | 568834 | JSilverSound | swish/whoosh | https://freesound.org/people/JSilverSound/sounds/568834/ |
| ol_metal_swoosh | Metal Swoosh | whoosh | CC0-1.0 | 682143 | HenKonen | Metal swoosh 1.wav | https://freesound.org/people/HenKonen/sounds/682143/ |
| ol_metallic_swipe | Metallic Swipe | whoosh | CC0-1.0 | 240640 | MissCellany | Metallic Whoosh.wav | https://freesound.org/people/MissCellany/sounds/240640/ |
| ol_motorbike_pass | Motorbike Pass | whoosh | CC0-1.0 | 432804 | JanIsAGuy | Passing motorcycle.wav | https://freesound.org/people/JanIsAGuy/sounds/432804/ |
| ol_page_turn | Page Turn | whoosh | CC0-1.0 | 136778 | davidbain | Page Turn | https://freesound.org/people/davidbain/sounds/136778/ |
| ol_paper_flip | Paper Flip | whoosh | CC0-1.0 | 82379 | gynation | paper flip 3.wav | https://freesound.org/people/gynation/sounds/82379/ |
| ol_paper_towel_rip | Paper Towel Rip | whoosh | CC0-1.0 | 576039 | superA20102 | PaperTowelRipping.wav | https://freesound.org/people/superA20102/sounds/576039/ |
| ol_race_car_pass_by | Race Car Pass By | whoosh | CC0-1.0 | 14830 | Heigh-hoo | MSchFerr.aif | https://freesound.org/people/Heigh-hoo/sounds/14830/ |
| ol_record_rewind | Record Rewind | whoosh | CC0-1.0 | 178555 | richienoodles | record rewind.mp3 | https://freesound.org/people/richienoodles/sounds/178555/ |
| ol_rocket_launch | Rocket Launch | whoosh | CC0-1.0 | 521377 | Jarusca | Rocket Launch | https://freesound.org/people/Jarusca/sounds/521377/ |
| ol_rope_swing | Rope Swing | whoosh | CC0-1.0 | 391968 | ssierra1202 | swinging rope | https://freesound.org/people/ssierra1202/sounds/391968/ |
| ol_rope_whoosh | Rope Whoosh | whoosh | CC0-1.0 | 875462 | IENBA | Whooshes | https://freesound.org/people/IENBA/sounds/875462/ |
| ol_sliding_door | Sliding Door | whoosh | CC0-1.0 | 452755 | musicandsoundyay | Sliding door opening and closing.wav | https://freesound.org/people/musicandsoundyay/sounds/452755/ |
| ol_slowed_whoosh | Slowed Whoosh | whoosh | CC0-1.0 | 814916 | Sadiquecat | Whoosh - Mosquito racket (Slowed down) 1 | https://freesound.org/people/Sadiquecat/sounds/814916/ |
| ol_smoke_puff | Smoke Puff | whoosh | CC0-1.0 | 714257 | qubodup | Puff of Smoke | https://freesound.org/people/qubodup/sounds/714257/ |
| ol_stick_swing | Stick Swing | whoosh | CC0-1.0 | 514162 | ZHRØ | Swinging axe.mp3 | https://freesound.org/people/ZHR%C3%98/sounds/514162/ |
| ol_stick_swish | Stick Swish | whoosh | CC0-1.0 | 352719 | Dalesome | Woosh (stick swung in the air) | https://freesound.org/people/Dalesome/sounds/352719/ |
| ol_stone_door_opening | Stone Door Opening | whoosh | CC0-1.0 | 243699 | ertfelda | Hidden Wall Opening | https://freesound.org/people/ertfelda/sounds/243699/ |
| ol_swift_swoosh | Swift Swoosh | whoosh | CC0-1.0 | 263595 | PorkMuncher | swoosh.wav | https://freesound.org/people/PorkMuncher/sounds/263595/ |
| ol_swipe_scrape | Swipe Scrape | whoosh | CC0-1.0 | 398404 | Caitlin_100 | Swipe/Scrape | https://freesound.org/people/Caitlin_100/sounds/398404/ |
| ol_sword_swing | Sword Swing | whoosh | CC0-1.0 | 522701 | julianmateo_ | Weapon, Sword, Metal sword, Swing, fast, impact | https://freesound.org/people/julianmateo_/sounds/522701/ |
| ol_sword_unsheath | Sword Unsheath | whoosh | CC0-1.0 | 175957 | freefire66 | swordraw.wav | https://freesound.org/people/freefire66/sounds/175957/ |
| ol_throw_whip | Throw Whip | whoosh | CC0-1.0 | 346373 | denao270 | Throwing / Whip Effect | https://freesound.org/people/denao270/sounds/346373/ |
| ol_umbrella_open | Umbrella Open | whoosh | CC0-1.0 | 463843 | filipiwo | opening the umbrella.wav | https://freesound.org/people/filipiwo/sounds/463843/ |
| ol_whip_crack | Whip Crack | whoosh | CC0-1.0 | 529925 | SciFiSounds | Whip Crack.m4a | https://freesound.org/people/SciFiSounds/sounds/529925/ |
| ol_whip_zoom_whoosh | Whip Zoom Whoosh | whoosh | CC0-1.0 | 486234 | BennettFilmTeacher | Whoosh For Whip Zoom | https://freesound.org/people/BennettFilmTeacher/sounds/486234/ |
| ol_whoosh_sweep | Whoosh Sweep | whoosh | CC0-1.0 | 449991 | DJT4NN3R | whoosh_long_high.wav | https://freesound.org/people/DJT4NN3R/sounds/449991/ |
| ol_wind_gust | Wind Gust | whoosh | CC0-1.0 | 381853 | sqeeeek | wind_gust_short_sqeeeek.wav | https://freesound.org/people/sqeeeek/sounds/381853/ |
| ol_wings_flap | Wings Flap | whoosh | CC0-1.0 | 389634 | _stubb | Wing Flap 1.wav | https://freesound.org/people/_stubb/sounds/389634/ |
| ol_boxing_punch | Boxing Punch | cinematic | CC0-1.0 | 348244 | newagesoup | PUNCH-BOXING-01.wav | https://freesound.org/people/newagesoup/sounds/348244/ |
| ol_braam_blast | Braam Blast | cinematic | CC0-1.0 | 592039 | XHALE303 | BRAAMS HIT - 2 | https://freesound.org/people/XHALE303/sounds/592039/ |
| ol_braam_hit | Braam Hit | cinematic | CC0-1.0 | 592041 | XHALE303 | BRAAMS and TIMPANI | https://freesound.org/people/XHALE303/sounds/592041/ |
| ol_brass_stab | Brass Stab | cinematic | CC0-1.0 | 350433 | bevibeldesign | Horn Stabs Entrance | https://freesound.org/people/bevibeldesign/sounds/350433/ |
| ol_build_up | Build Up | cinematic | CC0-1.0 | 138005 | cosmicchill | Build up Effect 4.wav | https://freesound.org/people/cosmicchill/sounds/138005/ |
| ol_cello_note | Cello Note | cinematic | CC0-1.0 | 329777 | speedyrce | Cello_mono.wav | https://freesound.org/people/speedyrce/sounds/329777/ |
| ol_choir_ahh | Choir Ahh | cinematic | CC0-1.0 | 392172 | random_intruder | AHHHH | https://freesound.org/people/random_intruder/sounds/392172/ |
| ol_church_bell_toll | Church Bell Toll | cinematic | CC0-1.0 | 378799 | kgeshev | BELL.wav | https://freesound.org/people/kgeshev/sounds/378799/ |
| ol_crash_impact | Crash Impact | cinematic | CC0-1.0 | 592388 | magnuswaker | Car Crash (with Glass) | https://freesound.org/people/magnuswaker/sounds/592388/ |
| ol_cymbal_swell | Cymbal Swell | cinematic | CC0-1.0 | 425434 | trivialAccapella | 18'' crash swell 2.aif | https://freesound.org/people/trivialAccapella/sounds/425434/ |
| ol_dark_bell_stroke | Dark Bell Stroke | cinematic | CC0-1.0 | 61031 | davinci79 | darkbell.wav | https://freesound.org/people/davinci79/sounds/61031/ |
| ol_dark_wind_drone | Dark Wind Drone | cinematic | CC0-1.0 | 807221 | BlueShrimp- | Mysterious_Weird_Wind_Drone_Cave_Whistle_Darkness_Ghost_Haunted_Spirit_24bit_48k_2ch_8s | https://freesound.org/people/BlueShrimp-/sounds/807221/ |
| ol_distant_boom | Distant Boom | cinematic | CC0-1.0 | 264031 | Logicogonist | low mid afar explosion 1.wav | https://freesound.org/people/Logicogonist/sounds/264031/ |
| ol_distant_thunder | Distant Thunder | cinematic | CC0-1.0 | 581124 | Fission9 | Distant Thunder 3 | https://freesound.org/people/Fission9/sounds/581124/ |
| ol_door_creak | Door Creak | cinematic | CC0-1.0 | 390323 | Lightnessko | Creaking | https://freesound.org/people/Lightnessko/sounds/390323/ |
| ol_downlifter | Downlifter | cinematic | CC0-1.0 | 172157 | maqsim | Lunar Downlifter FX 4.wav | https://freesound.org/people/maqsim/sounds/172157/ |
| ol_dramatic_gong | Dramatic Gong | cinematic | CC0-1.0 | 369428 | cabled_mess | Small Gong_Soft Hit_RAW | https://freesound.org/people/cabled_mess/sounds/369428/ |
| ol_dramatic_piano_chord | Dramatic Piano Chord | cinematic | CC0-1.0 | 467289 | XfiXy8 | Dissonant Piano Stinger.mp3 | https://freesound.org/people/XfiXy8/sounds/467289/ |
| ol_harp_flourish | Harp Flourish | cinematic | CC0-1.0 | 486952 | nathanmanaker | harp flourish | https://freesound.org/people/nathanmanaker/sounds/486952/ |
| ol_horror_sting | Horror Sting | cinematic | CC0-1.0 | 540213 | Za-Games | Metal Spring Pluck (Horror/Suspense Sting) | https://freesound.org/people/Za-Games/sounds/540213/ |
| ol_noise_riser | Noise Riser | cinematic | CC0-1.0 | 261415 | Stereo Surgeon | Percusive Noise Riser.wav | https://freesound.org/people/Stereo%20Surgeon/sounds/261415/ |
| ol_orchestra_hit | Orchestra Hit | cinematic | CC0-1.0 | 822414 | astro_denticle | Eb Orch Hit Sym 5 Op.67 - I [Beethoven] stab 03 | https://freesound.org/people/astro_denticle/sounds/822414/ |
| ol_orchestral_bass_drum_hit | Orchestral Bass Drum Hit | cinematic | CC0-1.0 | 385011 | Selector | hit of orchestral cymbals and bass drum | https://freesound.org/people/Selector/sounds/385011/ |
| ol_piano_string_hit | Piano String Hit | cinematic | CC0-1.0 | 148772 | Daphne_in_Wonderland | piano_string_hit_short 5 | https://freesound.org/people/Daphne_in_Wonderland/sounds/148772/ |
| ol_quick_riser | Quick Riser | cinematic | CC0-1.0 | 685256 | syntheffects | Riser sound effect short.wav | https://freesound.org/people/syntheffects/sounds/685256/ |
| ol_reveal_shimmer | Reveal Shimmer | cinematic | CC0-1.0 | 248143 | dpren | Coin Flip Shimmer | https://freesound.org/people/dpren/sounds/248143/ |
| ol_reversed_crash_cymbal | Reversed Crash Cymbal | cinematic | CC0-1.0 | 110218 | genocidalguitar | reverse crash.wav | https://freesound.org/people/genocidalguitar/sounds/110218/ |
| ol_rising_whoosh | Rising Whoosh | cinematic | CC0-1.0 | 346830 | Vendarro | Sharp rising Sound one | https://freesound.org/people/Vendarro/sounds/346830/ |
| ol_short_riser | Short Riser | cinematic | CC0-1.0 | 561207 | Rizzard | Riser | https://freesound.org/people/Rizzard/sounds/561207/ |
| ol_suspense_strings | Suspense Strings | cinematic | CC0-1.0 | 196002 | jdagenet | Suspense_Strings_001.wav | https://freesound.org/people/jdagenet/sounds/196002/ |
| ol_taiko_drum | Taiko Drum | cinematic | CC0-1.0 | 347126 | NovaSoundTechnology | Mystic Power Taiko Tiko Bass Kick Drum - Nova Sound | https://freesound.org/people/NovaSoundTechnology/sounds/347126/ |
| ol_tension_riser | Tension Riser | cinematic | CC0-1.0 | 840719 | SoundEffectsForAll | Simple Riser | https://freesound.org/people/SoundEffectsForAll/sounds/840719/ |
| ol_thunder_clap | Thunder Clap | cinematic | CC0-1.0 | 436794 | roboroo | Thunder Clap2 | https://freesound.org/people/roboroo/sounds/436794/ |
| ol_ticking_clock | Ticking Clock | cinematic | CC0-1.0 | 130388 | olver | Clock ticking | https://freesound.org/people/olver/sounds/130388/ |
| ol_timpani_roll | Timpani Roll | cinematic | CC0-1.0 | 234 | Erratic | timpaniroll02.wav | https://freesound.org/people/Erratic/sounds/234/ |
| ol_trailer_hit | Trailer Hit | cinematic | CC0-1.0 | 513110 | Wakerone | Cinematic Trailer Hit Explosion CC0.mp3 | https://freesound.org/people/Wakerone/sounds/513110/ |
| ol_trailer_string_ending | Trailer String Ending | cinematic | CC0-1.0 | 410548 | mriedl | String Ending | https://freesound.org/people/mriedl/sounds/410548/ |
| ol_train_horn_blast | Train Horn Blast | cinematic | CC0-1.0 | 647667 | JotrainG | Train Horn passenger - long blast (Electric Multiple Unit).mp3 | https://freesound.org/people/JotrainG/sounds/647667/ |
| ol_victory_fanfare | Victory Fanfare | cinematic | CC0-1.0 | 415504 | Exchanger | Tadaa.wav | https://freesound.org/people/Exchanger/sounds/415504/ |
| ol_vinyl_rewind | Vinyl Rewind | cinematic | CC0-1.0 | 842582 | loganzsound | Vinyl Rewind Dark 01 | https://freesound.org/people/loganzsound/sounds/842582/ |
| ol_war_horn | War Horn | cinematic | CC0-1.0 | 539956 | adharca | war horn.wav | https://freesound.org/people/adharca/sounds/539956/ |
| ol_anvil_hammer | Anvil Hammer | impact | CC0-1.0 | 386099 | ldezem | Anvil - Lokomo A 100 kg - Hammer on back 1 time | https://freesound.org/people/ldezem/sounds/386099/ |
| ol_anvil_strike | Anvil Strike | impact | CC0-1.0 | 270588 | michorvath | Anvil Hit 2 | https://freesound.org/people/michorvath/sounds/270588/ |
| ol_arrow_hit_target | Arrow Hit Target | impact | CC0-1.0 | 321129 | dleigh | arrow hitting target.wav | https://freesound.org/people/dleigh/sounds/321129/ |
| ol_assault_rifle_shot | Assault Rifle Shot | impact | CC0-1.0 | 404560 | SuperPhat | AssaultRifle3.wav | https://freesound.org/people/SuperPhat/sounds/404560/ |
| ol_backyard_gate_close | Backyard Gate Close | impact | CC0-1.0 | 404069 | swordofkings128 | Backyard gate close | https://freesound.org/people/swordofkings128/sounds/404069/ |
| ol_baking_pan_clang | Baking Pan Clang | impact | CC0-1.0 | 125404 | jasonLON | Metallic Clang.aif | https://freesound.org/people/jasonLON/sounds/125404/ |
| ol_body_fall | Body Fall | impact | CC0-1.0 | 417994 | DylanTheFish | Body fall.wav | https://freesound.org/people/DylanTheFish/sounds/417994/ |
| ol_books_dropping | Books Dropping | impact | CC0-1.0 | 178611 | deleted_user_3280201 | Books Dropping | https://freesound.org/people/deleted_user_3280201/sounds/178611/ |
| ol_bullet_ricochets | Bullet Ricochets | impact | CC0-1.0 | 30932 | aust_paul | bullet ricochet.wav | https://freesound.org/people/aust_paul/sounds/30932/ |
| ol_car_door_close | Car Door Close | impact | CC0-1.0 | 208695 | monotraum | car door close.wav | https://freesound.org/people/monotraum/sounds/208695/ |
| ol_car_trunk_slam | Car Trunk Slam | impact | CC0-1.0 | 452550 | kyles | auto trunk close hard semi slam from outside.wav | https://freesound.org/people/kyles/sounds/452550/ |
| ol_cartoon_metal_hit | Cartoon Metal Hit | impact | CC0-1.0 | 209771 | Johnnyfarmer | Metal Hit Cartoon | https://freesound.org/people/Johnnyfarmer/sounds/209771/ |
| ol_chain_pull | Chain Pull | impact | CC0-1.0 | 386174 | ldezem | Chain pulley 750kg - Chain pull | https://freesound.org/people/ldezem/sounds/386174/ |
| ol_cracking_wood | Cracking Wood | impact | CC0-1.0 | 183450 | utsuru | Wood Crack 5 | https://freesound.org/people/utsuru/sounds/183450/ |
| ol_crate_break | Crate Break | impact | CC0-1.0 | 66778 | kevinkace | Crate Break 2.wav | https://freesound.org/people/kevinkace/sounds/66778/ |
| ol_deep_metal_clang | Deep Metal Clang | impact | CC0-1.0 | 201094 | BlenderDiplom | Deep metal clang | https://freesound.org/people/BlenderDiplom/sounds/201094/ |
| ol_dumpster_kick | Dumpster Kick | impact | CC0-1.0 | 344592 | kmyers1316 | Kicking_Dumpster.wav | https://freesound.org/people/kmyers1316/sounds/344592/ |
| ol_firecracker_explosion | Firecracker Explosion | impact | CC0-1.0 | 609588 | unfa | Firecracker Explosion | https://freesound.org/people/unfa/sounds/609588/ |
| ol_floor_tom_hits | Floor Tom Hits | impact | CC0-1.0 | 30822 | hello_flowers | Tomtom6_TribalFloor.wav | https://freesound.org/people/hello_flowers/sounds/30822/ |
| ol_foot_stomp | Foot Stomp | impact | CC0-1.0 | 46520 | stomachache | stomp1.WAV | https://freesound.org/people/stomachache/sounds/46520/ |
| ol_glass_break | Glass Break | impact | CC0-1.0 | 141563 | avrahamy | Glass Break | https://freesound.org/people/avrahamy/sounds/141563/ |
| ol_glass_shatter | Glass Shatter | impact | CC0-1.0 | 389804 | krnash | Shattering Glass.wav | https://freesound.org/people/krnash/sounds/389804/ |
| ol_gun_cocking | Gun Cocking | impact | CC0-1.0 | 545958 | Cloud-10 | Gun Cocking Sound.mp3 | https://freesound.org/people/Cloud-10/sounds/545958/ |
| ol_karate_chop | Karate Chop | impact | CC0-1.0 | 423526 | ccolbert70Eagles23 | Karate Chop.m4a | https://freesound.org/people/ccolbert70Eagles23/sounds/423526/ |
| ol_metal_door_slam | Metal Door Slam | impact | CC0-1.0 | 48980 | Lunardrive | Metal Door Slam_SoundSmith.wav | https://freesound.org/people/Lunardrive/sounds/48980/ |
| ol_metal_pipe_hit | Metal Pipe Hit | impact | CC0-1.0 | 104373 | RutgerMuller | Metallic Pipe Hits on Concrete in Basement.aif | https://freesound.org/people/RutgerMuller/sounds/104373/ |
| ol_metal_sheet_hit | Metal Sheet Hit | impact | CC0-1.0 | 262516 | Stereo Surgeon | Metal Sheet Hit | https://freesound.org/people/Stereo%20Surgeon/sounds/262516/ |
| ol_piano_slam | Piano Slam | impact | CC0-1.0 | 190821 | Dead_Tegan | Piano Slam | https://freesound.org/people/Dead_Tegan/sounds/190821/ |
| ol_pistol_shot | Pistol Shot | impact | CC0-1.0 | 163456 | LeMudCrab | Pistol Shot | https://freesound.org/people/LeMudCrab/sounds/163456/ |
| ol_plate_breaking | Plate Breaking | impact | CC0-1.0 | 511764 | jerry.berumen | plate_breaking.wav | https://freesound.org/people/jerry.berumen/sounds/511764/ |
| ol_pot_lid_close | Pot Lid Close | impact | CC0-1.0 | 389172 | akennedybrewer | Clsoing pot lid.wav | https://freesound.org/people/akennedybrewer/sounds/389172/ |
| ol_rocks_falling | Rocks Falling | impact | CC0-1.0 | 426318 | MTJohnson | Rocks Falling.wav | https://freesound.org/people/MTJohnson/sounds/426318/ |
| ol_sandbag_pick_up_and_drop | Sandbag Pick Up and Drop | impact | CC0-1.0 | 623691 | launchsite | sandbag pick up and drop.wav | https://freesound.org/people/launchsite/sounds/623691/ |
| ol_sandbag_punch | Sandbag Punch | impact | CC0-1.0 | 185539 | martian | sandbag punch_single1.wav | https://freesound.org/people/martian/sounds/185539/ |
| ol_shotgun_blast | Shotgun Blast | impact | CC0-1.0 | 266105 | Marregheriti | shotgun.wav | https://freesound.org/people/Marregheriti/sounds/266105/ |
| ol_snare_hit | Snare Hit | impact | CC0-1.0 | 13750 | hookhead | snare 2.aif | https://freesound.org/people/hookhead/sounds/13750/ |
| ol_snowball_hit | Snowball Hit | impact | CC0-1.0 | 238895 | Olichite | FX_SNOWBALL_HITS_WINDOW_OUTSIDE.wav | https://freesound.org/people/Olichite/sounds/238895/ |
| ol_sword_draw | Sword Draw | impact | CC0-1.0 | 423935 | fielastro | Draw sword#1.wav | https://freesound.org/people/fielastro/sounds/423935/ |
| ol_sword_hit | Sword Hit | impact | CC0-1.0 | 175949 | freefire66 | My Sword Hit 1.wav.wav | https://freesound.org/people/freefire66/sounds/175949/ |
| ol_sword_impact | Sword Impact | impact | CC0-1.0 | 547042 | CogFireStudios | Hit Impact Sword 3 | https://freesound.org/people/CogFireStudios/sounds/547042/ |
| ol_table_slam | Table Slam | impact | CC0-1.0 | 364835 | KenRT | Table Slam.wav | https://freesound.org/people/KenRT/sounds/364835/ |
| ol_tom_hit | Tom Hit | impact | CC0-1.0 | 488461 | Trvth | HiTom1Drum.wav | https://freesound.org/people/Trvth/sounds/488461/ |
| ol_trash_can_dump | Trash Can Dump | impact | CC0-1.0 | 383461 | deleted_user_7146007 | Dumping Trash in a Trash Can | https://freesound.org/people/deleted_user_7146007/sounds/383461/ |
| ol_trash_can_lid_open_close | Trash Can Lid Open Close | impact | CC0-1.0 | 660566 | cfedorek16 | Trash can lid; openclose.wav | https://freesound.org/people/cfedorek16/sounds/660566/ |
| ol_wood_smash | Wood Smash | impact | CC0-1.0 | 553886 | sukondi | Smash Sound Effect / Smash/knock wood | https://freesound.org/people/sukondi/sounds/553886/ |
| ol_wooden_chest_close | Wooden Chest Close | impact | CC0-1.0 | 732683 | LewisEmmott5 | Wooden Chest Closed Soft | https://freesound.org/people/LewisEmmott5/sounds/732683/ |
| ol_wooden_crate_break | Wooden Crate Break | impact | CC0-1.0 | 66780 | kevinkace | Crate Break 4.wav | https://freesound.org/people/kevinkace/sounds/66780/ |
| ol_alarm_clock | Alarm Clock | notify | CC0-1.0 | 209536 | jackjames_tomknevitt | alarm clock.wav | https://freesound.org/people/jackjames_tomknevitt/sounds/209536/ |
| ol_bell_tree | Bell Tree | notify | CC0-1.0 | 375595 | sgossner | Bell Tree (bell_tree_metalscrape1.wav) | https://freesound.org/people/sgossner/sounds/375595/ |
| ol_bicycle_bell | Bicycle Bell | notify | CC0-1.0 | 81875 | bsumusictech | Bike Bell.wav | https://freesound.org/people/bsumusictech/sounds/81875/ |
| ol_bottle_clink | Bottle Clink | notify | CC0-1.0 | 416288 | Fugeni | Empty Beer Bottles Clinking, Clanking.wav | https://freesound.org/people/Fugeni/sounds/416288/ |
| ol_celesta_glissando | Celesta Glissando | notify | CC0-1.0 | 823181 | HappyPizzaBread | glissando_celesta | https://freesound.org/people/HappyPizzaBread/sounds/823181/ |
| ol_crystal_bell | Crystal Bell | notify | CC0-1.0 | 639429 | LaurenPonder | Crystal Twinkle | https://freesound.org/people/LaurenPonder/sounds/639429/ |
| ol_desk_bell | Desk Bell | notify | CC0-1.0 | 685111 | tonmayster | desk bell center.mp3 | https://freesound.org/people/tonmayster/sounds/685111/ |
| ol_elevator_ding | Elevator Ding | notify | CC0-1.0 | 467299 | XfiXy8 | Elevator Ding.wav | https://freesound.org/people/XfiXy8/sounds/467299/ |
| ol_glass_ding | Glass Ding | notify | CC0-1.0 | 127149 | Daphne_in_Wonderland | ding.wav | https://freesound.org/people/Daphne_in_Wonderland/sounds/127149/ |
| ol_glass_tap | Glass Tap | notify | CC0-1.0 | 262958 | Unicornaphobist | Glass Tap.wav | https://freesound.org/people/Unicornaphobist/sounds/262958/ |
| ol_glockenspiel_ding | Glockenspiel Ding | notify | CC0-1.0 | 456965 | FunWithSound | Short Success Sound Glockenspiel Treasure Video Game.mp3 | https://freesound.org/people/FunWithSound/sounds/456965/ |
| ol_hand_bell | Hand Bell | notify | CC0-1.0 | 396551 | Techienanna | Bell ringing & dropping.wav | https://freesound.org/people/Techienanna/sounds/396551/ |
| ol_handpan_note | Handpan Note | notify | CC0-1.0 | 493864 | GeorgeNaimeh | handpan-C#.wav | https://freesound.org/people/GeorgeNaimeh/sounds/493864/ |
| ol_happy_bell_ring | Happy Bell Ring | notify | CC0-1.0 | 116779 | domrodrig | Ringing bell - happy.wav | https://freesound.org/people/domrodrig/sounds/116779/ |
| ol_kalimba_note | Kalimba Note | notify | CC0-1.0 | 88259 | ttptp | B.wav | https://freesound.org/people/ttptp/sounds/88259/ |
| ol_kitchen_timer | Kitchen Timer | notify | CC0-1.0 | 670891 | knufds | Buzzer alert- Lux Kitchen Timer.wav | https://freesound.org/people/knufds/sounds/670891/ |
| ol_kyoto_temple_bell | Kyoto Temple Bell | notify | CC0-1.0 | 131348 | nahmandub | Bell at Daitokuji temple,kyoto.wav | https://freesound.org/people/nahmandub/sounds/131348/ |
| ol_level_up_chime | Level Up Chime | notify | CC0-1.0 | 266100 | Marregheriti | level up.wav | https://freesound.org/people/Marregheriti/sounds/266100/ |
| ol_like_button | Like Button | notify | CC0-1.0 | 714568 | LilMati | Like Button Click - Thumbs Up Feedback SFX | https://freesound.org/people/LilMati/sounds/714568/ |
| ol_marimba_tag | Marimba Tag | notify | CC0-1.0 | 395502 | plasterbrain | Awkward Tag | https://freesound.org/people/plasterbrain/sounds/395502/ |
| ol_microwave_done | Microwave Done | notify | CC0-1.0 | 11587 | samplecat | microwave ding.WAV | https://freesound.org/people/samplecat/sounds/11587/ |
| ol_old_phone_ring | Old Phone Ring | notify | CC0-1.0 | 332073 | meisterleise | Telephone Ring (old German W48) | https://freesound.org/people/meisterleise/sounds/332073/ |
| ol_phone_vibrate | Phone Vibrate | notify | CC0-1.0 | 515295 | Breviceps | Phone vibration | https://freesound.org/people/Breviceps/sounds/515295/ |
| ol_ride_cymbal_bell | Ride Cymbal Bell | notify | CC0-1.0 | 46446 | pjcohen | Zildjian Transitional Stamp Sizzle Ride Cymbal Bell Hit.wav | https://freesound.org/people/pjcohen/sounds/46446/ |
| ol_school_bell | School Bell | notify | CC0-1.0 | 378394 | deleted_user_7020630 | School bell.wav | https://freesound.org/people/deleted_user_7020630/sounds/378394/ |
| ol_ship_bell | Ship Bell | notify | CC0-1.0 | 353232 | Sojan | Ship Bell Two Chimes | https://freesound.org/people/Sojan/sounds/353232/ |
| ol_singing_bowl | Singing Bowl | notify | CC0-1.0 | 271370 | inoshirodesign | singing bowl strike sound | https://freesound.org/people/inoshirodesign/sounds/271370/ |
| ol_sleigh_bells | Sleigh Bells | notify | CC0-1.0 | 369506 | Selector | Sleigh bells hit | https://freesound.org/people/Selector/sounds/369506/ |
| ol_subtle_ping | Subtle Ping | notify | CC0-1.0 | 341871 | edschaefer | Ping.wav | https://freesound.org/people/edschaefer/sounds/341871/ |
| ol_subway_door_chime | Subway Door Chime | notify | CC0-1.0 | 434085 | cbrews | Subway MTA Door Close Chime | https://freesound.org/people/cbrews/sounds/434085/ |
| ol_tibetan_bowl | Tibetan Bowl | notify | CC0-1.0 | 718293 | pazdalma | 1 gong Tibetan bowl | https://freesound.org/people/pazdalma/sounds/718293/ |
| ol_toy_steel_drum | Toy Steel Drum | notify | CC0-1.0 | 194080 | potentjello | Toy Steel Drum 6.wav | https://freesound.org/people/potentjello/sounds/194080/ |
| ol_triangle_ding | Triangle Ding | notify | CC0-1.0 | 349503 | cabled_mess | Triangle_Open_02 | https://freesound.org/people/cabled_mess/sounds/349503/ |
| ol_tubular_bell | Tubular Bell | notify | CC0-1.0 | 209988 | ani_music | Phased Tubular Bell | https://freesound.org/people/ani_music/sounds/209988/ |
| ol_vibraphone_chord | Vibraphone Chord | notify | CC0-1.0 | 495674 | jack_urbanski | Vibraphone Chord | https://freesound.org/people/jack_urbanski/sounds/495674/ |
| ol_violin_pizzicato | Violin Pizzicato | notify | CC0-1.0 | 374532 | sgossner | Violin Section - pizzicato - F#5 (VlnEns_Pizz_G4_v2_rr2.wav) | https://freesound.org/people/sgossner/sounds/374532/ |
| ol_wooden_chime | Wooden Chime | notify | CC0-1.0 | 66220 | PercussionFiend | bamboo1.wav | https://freesound.org/people/PercussionFiend/sounds/66220/ |
| ol_xylophone_alert | Xylophone Alert | notify | CC0-1.0 | 695547 | shaino123 | Cartoon Blink (Xylophone) | https://freesound.org/people/shaino123/sounds/695547/ |
| ol_balloon_squeak | Balloon Squeak | pop | CC0-1.0 | 235535 | simosco | balloon rub.wav | https://freesound.org/people/simosco/sounds/235535/ |
| ol_bottle_open | Bottle Open | pop | CC0-1.0 | 235904 | beansqueso31 | Glass bottle open.wav | https://freesound.org/people/beansqueso31/sounds/235904/ |
| ol_bubble_burst | Bubble Burst | pop | CC0-1.0 | 842185 | AardsReal | Bubble Burst Free | https://freesound.org/people/AardsReal/sounds/842185/ |
| ol_bubbling_water | Bubbling Water | pop | CC0-1.0 | 875132 | hotpin7 | Guggling/Bubbling Water | https://freesound.org/people/hotpin7/sounds/875132/ |
| ol_can_open | Can Open | pop | CC0-1.0 | 61392 | gleepglop | BeerCanOpening.aif | https://freesound.org/people/gleepglop/sounds/61392/ |
| ol_cartoon_drip | Cartoon Drip | pop | CC0-1.0 | 221091 | AlaskaRobotics | cartoon pop or drip | https://freesound.org/people/AlaskaRobotics/sounds/221091/ |
| ol_cartoon_kiss | Cartoon Kiss | pop | CC0-1.0 | 444493 | Breviceps | Cartoon Smooch | https://freesound.org/people/Breviceps/sounds/444493/ |
| ol_crunching_chips | Crunching Chips | pop | CC0-1.0 | 393816 | TheDCHeck | Crunching Chips.wav | https://freesound.org/people/TheDCHeck/sounds/393816/ |
| ol_ice_cubes_in_water | Ice Cubes in Water | pop | CC0-1.0 | 235548 | SkeetMasterFunk69 | Ice cubes in water.wav | https://freesound.org/people/SkeetMasterFunk69/sounds/235548/ |
| ol_jump_in_water | Jump in Water | pop | CC0-1.0 | 280219 | yurkobb | jump-into-water.flac | https://freesound.org/people/yurkobb/sounds/280219/ |
| ol_kiss_smack | Kiss Smack | pop | CC0-1.0 | 691904 | hollandm | Lip smack 1 (long) | https://freesound.org/people/hollandm/sounds/691904/ |
| ol_lid_pop | Lid Pop | pop | CC0-1.0 | 350617 | supersnd | bottle lid | https://freesound.org/people/supersnd/sounds/350617/ |
| ol_lip_cork_pop | Lip Cork Pop | pop | CC0-1.0 | 202230 | deraj | Pop sound | https://freesound.org/people/deraj/sounds/202230/ |
| ol_loud_chewing | Loud Chewing | pop | CC0-1.0 | 618528 | Jarebear1223 | Loud chewing | https://freesound.org/people/Jarebear1223/sounds/618528/ |
| ol_marble_drop | Marble Drop | pop | CC0-1.0 | 240313 | D.S.G. | marble drop | https://freesound.org/people/D.S.G./sounds/240313/ |
| ol_message_pop | Message Pop | pop | CC0-1.0 | 537061 | ImAFoley | Message Pop Sound | https://freesound.org/people/ImAFoley/sounds/537061/ |
| ol_pool_splash | Pool Splash | pop | CC0-1.0 | 243519 | audiosmedia | water splash | https://freesound.org/people/audiosmedia/sounds/243519/ |
| ol_popcorn_shake | Popcorn Shake | pop | CC0-1.0 | 264168 | Reitanna | shake popcorn bag2.wav | https://freesound.org/people/Reitanna/sounds/264168/ |
| ol_small_splash | Small Splash | pop | CC0-1.0 | 9508 | petenice | SPLASH.wav | https://freesound.org/people/petenice/sounds/9508/ |
| ol_soda_bottle_fizz | Soda Bottle Fizz | pop | CC0-1.0 | 207562 | jwsoundfoley | open 24oz soda bottle outdoors long fizz explode | https://freesound.org/people/jwsoundfoley/sounds/207562/ |
| ol_soft_pop | Soft Pop | pop | CC0-1.0 | 776443 | chaferwitt | pop out, bubble, soft bursting | https://freesound.org/people/chaferwitt/sounds/776443/ |
| ol_toaster_pop | Toaster Pop | pop | CC0-1.0 | 426370 | pbharri | Toaster | https://freesound.org/people/pbharri/sounds/426370/ |
| ol_uncork | Uncork | pop | CC0-1.0 | 818930 | Centraca | Open or Uncork Champagne Bottle 1 | https://freesound.org/people/Centraca/sounds/818930/ |
| ol_water_drip | Water Drip | pop | CC0-1.0 | 51754 | erkanozan | Water Drip 01.wav | https://freesound.org/people/erkanozan/sounds/51754/ |
| ol_water_droplet | Water Droplet | pop | CC0-1.0 | 371274 | Mafon2 | Water Click | https://freesound.org/people/Mafon2/sounds/371274/ |
| ol_water_plop | Water Plop | pop | CC0-1.0 | 369952 | MiSchy | Plop_1.wav | https://freesound.org/people/MiSchy/sounds/369952/ |
| ol_water_splash | Water Splash | pop | CC0-1.0 | 420223 | 14FPanska_Nemec_Petr | 37 - 16 Water splash.WAV | https://freesound.org/people/14FPanska_Nemec_Petr/sounds/420223/ |
| ol_apple_crunch | Apple Crunch | cartoon | CC0-1.0 | 679879 | AKkingStudio | Apple Crunch.mp3 | https://freesound.org/people/AKkingStudio/sounds/679879/ |
| ol_baby_giggle | Baby Giggle | cartoon | CC0-1.0 | 458645 | jamesmbock | babygiggle.mp3 | https://freesound.org/people/jamesmbock/sounds/458645/ |
| ol_balloon_inflate | Balloon Inflate | cartoon | CC0-1.0 | 82130 | Gniffelbaf | Balloon-Inflate-01.wav | https://freesound.org/people/Gniffelbaf/sounds/82130/ |
| ol_bicycle_horn_honk | Bicycle Horn Honk | cartoon | CC0-1.0 | 188039 | AntumDeluge | Bicycle Horn | https://freesound.org/people/AntumDeluge/sounds/188039/ |
| ol_big_yawn | Big Yawn | cartoon | CC0-1.0 | 221519 | Danieka | yawning | https://freesound.org/people/Danieka/sounds/221519/ |
| ol_bouncy_spring | Bouncy Spring | cartoon | CC0-1.0 | 540788 | magnuswaker | Boing 1 | https://freesound.org/people/magnuswaker/sounds/540788/ |
| ol_cartoon_fall | Cartoon Fall | cartoon | CC0-1.0 | 395443 | plasterbrain | Cartoon Fall | https://freesound.org/people/plasterbrain/sounds/395443/ |
| ol_cartoon_pop_up | Cartoon Pop Up | cartoon | CC0-1.0 | 19284 | martian | cartoon poppyup appearances -0001.aiff | https://freesound.org/people/martian/sounds/19284/ |
| ol_cartoon_slip | Cartoon Slip | cartoon | CC0-1.0 | 131931 | mcpable | Slips air release v4 | https://freesound.org/people/mcpable/sounds/131931/ |
| ol_cartoon_splat | Cartoon Splat | cartoon | CC0-1.0 | 55234 | SlykMrByches | Splattt.mp3 | https://freesound.org/people/SlykMrByches/sounds/55234/ |
| ol_cartoon_stampede | Cartoon Stampede | cartoon | CC0-1.0 | 200185 | martian | cartoon crowd step run stampede.wav | https://freesound.org/people/martian/sounds/200185/ |
| ol_clown_horn | Clown Horn | cartoon | CC0-1.0 | 482657 | Joao_Janz | Clown Horn 1_1 | https://freesound.org/people/Joao_Janz/sounds/482657/ |
| ol_comic_bonk | Comic Bonk | cartoon | CC0-1.0 | 466202 | Harrisando | Bonk.wav | https://freesound.org/people/Harrisando/sounds/466202/ |
| ol_cuckoo_clock | Cuckoo Clock | cartoon | CC0-1.0 | 371784 | Iamgiorgio | G4_cuckoo in clock.mp3 | https://freesound.org/people/Iamgiorgio/sounds/371784/ |
| ol_falling_dominoes | Falling Dominoes | cartoon | CC0-1.0 | 465579 | gutiyvon | YVONNE Dominoes.wav | https://freesound.org/people/gutiyvon/sounds/465579/ |
| ol_funny_honk | Funny Honk | cartoon | CC0-1.0 | 251611 | inplay | Clown_Horn.mp3 | https://freesound.org/people/inplay/sounds/251611/ |
| ol_group_yay | Group Yay | cartoon | CC0-1.0 | 162395 | zut50 | yay.mp3 | https://freesound.org/people/zut50/sounds/162395/ |
| ol_hiccup | Hiccup | cartoon | CC0-1.0 | 250140 | Hephaestus | Adult Male Hiccup | https://freesound.org/people/Hephaestus/sounds/250140/ |
| ol_jaw_harp_twang | Jaw Harp Twang | cartoon | CC0-1.0 | 95600 | 3bagbrew | jaw_harp2.mp3 | https://freesound.org/people/3bagbrew/sounds/95600/ |
| ol_jingle_bell_hit | Jingle Bell Hit | cartoon | CC0-1.0 | 100423 | nfrae | Jingle Bells.wav | https://freesound.org/people/nfrae/sounds/100423/ |
| ol_kazoo | Kazoo | cartoon | CC0-1.0 | 176585 | sgarrison2127 | kazoo swoop (reverse) | https://freesound.org/people/sgarrison2127/sounds/176585/ |
| ol_kids_laugh | Kids Laugh | cartoon | CC0-1.0 | 371342 | Iamgiorgio | D2_kidslaughing.mp3 | https://freesound.org/people/Iamgiorgio/sounds/371342/ |
| ol_kids_wow | Kids Wow | cartoon | CC0-1.0 | 487514 | NicknameLarry | Kid Says "Wow" | https://freesound.org/people/NicknameLarry/sounds/487514/ |
| ol_lego_brick_click | Lego Brick Click | cartoon | CC0-1.0 | 203939 | 18hiltc | Lego Piece Pressed.wav | https://freesound.org/people/18hiltc/sounds/203939/ |
| ol_magic_mallet | Magic Mallet | cartoon | CC0-1.0 | 349201 | Hotlavaman | Magic mallet.wav | https://freesound.org/people/Hotlavaman/sounds/349201/ |
| ol_magic_wand | Magic Wand | cartoon | CC0-1.0 | 506939 | Nakhas | Magic spell (small positive) | https://freesound.org/people/Nakhas/sounds/506939/ |
| ol_party_horn | Party Horn | cartoon | CC0-1.0 | 170583 | audiosmedia | Party horn.wav | https://freesound.org/people/audiosmedia/sounds/170583/ |
| ol_raspberry | Raspberry | cartoon | CC0-1.0 | 97979 | oldedgar | Raspberry.aif | https://freesound.org/people/oldedgar/sounds/97979/ |
| ol_rubber_duck_squeak | Rubber Duck Squeak | cartoon | CC0-1.0 | 685067 | Slothfully_So | Rubber Duck | https://freesound.org/people/Slothfully_So/sounds/685067/ |
| ol_slurp_drink | Slurp Drink | cartoon | CC0-1.0 | 344593 | kmyers1316 | Slurpping_Straw.wav | https://freesound.org/people/kmyers1316/sounds/344593/ |
| ol_small_boing | Small Boing | cartoon | CC0-1.0 | 88451 | davidou | Boing.wav | https://freesound.org/people/davidou/sounds/88451/ |
| ol_sneeze | Sneeze | cartoon | CC0-1.0 | 54505 | moxobna | sneeze.wav | https://freesound.org/people/moxobna/sounds/54505/ |
| ol_squeaky_toy | Squeaky Toy | cartoon | CC0-1.0 | 686447 | donblaxter | Squeaky Toy Sound Effect | https://freesound.org/people/donblaxter/sounds/686447/ |
| ol_squeaky_wheels | Squeaky Wheels | cartoon | CC0-1.0 | 389687 | Shamewap | Squeaky Wheels.wav | https://freesound.org/people/Shamewap/sounds/389687/ |
| ol_toy_piano_note | Toy Piano Note | cartoon | CC0-1.0 | 218456 | thomasjaunism | Toy Piano | https://freesound.org/people/thomasjaunism/sounds/218456/ |
| ol_toy_whistle | Toy Whistle | cartoon | CC0-1.0 | 162803 | timgormly | Toy Train Whistle3.aif | https://freesound.org/people/timgormly/sounds/162803/ |
| ol_water_gulp | Water Gulp | cartoon | CC0-1.0 | 56271 | Q.K. | Water_Gulp.wav | https://freesound.org/people/Q.K./sounds/56271/ |
| ol_wind_up_toy | Wind Up Toy | cartoon | CC0-1.0 | 162804 | timgormly | Wind-up4.aif | https://freesound.org/people/timgormly/sounds/162804/ |
| ol_wobble | Wobble | cartoon | CC0-1.0 | 134056 | LeBelgeElectrod | Wobble.wav | https://freesound.org/people/LeBelgeElectrod/sounds/134056/ |
| ol_wolf_whistle | Wolf Whistle | cartoon | CC0-1.0 | 241258 | deleted_user_4389770 | Wolf  Whistle.wav | https://freesound.org/people/deleted_user_4389770/sounds/241258/ |
| ol_xylophone_run | Xylophone Run | cartoon | CC0-1.0 | 823182 | HappyPizzaBread | glissando_xylophone | https://freesound.org/people/HappyPizzaBread/sounds/823182/ |
| ol_audience_laugh | Audience Laugh | comedy | CC0-1.0 | 324894 | deleted_user_2104797 | Crowd laugh.wav | https://freesound.org/people/deleted_user_2104797/sounds/324894/ |
| ol_big_crowd_cheer | Big Crowd Cheer | comedy | CC0-1.0 | 333404 | jayfrosting | Cheer 2.wav | https://freesound.org/people/jayfrosting/sounds/333404/ |
| ol_cavalry_charge_organ | Cavalry Charge Organ | comedy | CC0-1.0 | 380696 | vckhaze | Baseball calvary sting long sustain.wav | https://freesound.org/people/vckhaze/sounds/380696/ |
| ol_cowbell | Cowbell | comedy | CC0-1.0 | 75338 | Neotone | Cowbell.wav | https://freesound.org/people/Neotone/sounds/75338/ |
| ol_crowd_aww | Crowd Aww | comedy | CC0-1.0 | 124996 | phmiller42 | aww.wav | https://freesound.org/people/phmiller42/sounds/124996/ |
| ol_crowd_boo | Crowd Boo | comedy | CC0-1.0 | 353925 | dr_skitz | boo.wav | https://freesound.org/people/dr_skitz/sounds/353925/ |
| ol_dun_dun_dun | Dun Dun Dun | comedy | CC0-1.0 | 668130 | notKlaatu | Dun-dun-duuuuun | https://freesound.org/people/notKlaatu/sounds/668130/ |
| ol_evil_laugh | Evil Laugh | comedy | CC0-1.0 | 478934 | kintana24 | evil laugh.wav | https://freesound.org/people/kintana24/sounds/478934/ |
| ol_fail_wah_wah | Fail Wah Wah | comedy | CC0-1.0 | 835112 | YoshikaMiyafuji | Fail Sound (Wa-Wa-Wah, with Staccato) | https://freesound.org/people/YoshikaMiyafuji/sounds/835112/ |
| ol_girl_laugh | Girl Laugh | comedy | CC0-1.0 | 119450 | lmbubec | Girl Laugh.wav | https://freesound.org/people/lmbubec/sounds/119450/ |
| ol_goblin_cackle | Goblin Cackle | comedy | CC0-1.0 | 202096 | spookymodem | Goblin Cackle.wav | https://freesound.org/people/spookymodem/sounds/202096/ |
| ol_hmm_thinking | Hmm Thinking | comedy | CC0-1.0 | 170768 | esperar | Hmm question.wav | https://freesound.org/people/esperar/sounds/170768/ |
| ol_long_sigh | Long Sigh | comedy | CC0-1.0 | 146769 | elle-trudgett | Sigh1.wav | https://freesound.org/people/elle-trudgett/sounds/146769/ |
| ol_ouch | Ouch | comedy | CC0-1.0 | 274717 | SexyNakedBunny | ouch.mp3 | https://freesound.org/people/SexyNakedBunny/sounds/274717/ |
| ol_referee_whistle | Referee Whistle | comedy | CC0-1.0 | 218318 | SpliceSound | Referee whistle blow, gymnasium.wav | https://freesound.org/people/SpliceSound/sounds/218318/ |
| ol_reverse_cymbal | Reverse Cymbal | comedy | CC0-1.0 | 9523 | burnttoys | cymbal-reversed-glassy-resonance.wav | https://freesound.org/people/burnttoys/sounds/9523/ |
| ol_slow_clap | Slow Clap | comedy | CC0-1.0 | 561020 | TurboFool | Light, slow uncomfortable clapping | https://freesound.org/people/TurboFool/sounds/561020/ |
| ol_small_crowd_cheering | Small Crowd Cheering | comedy | CC0-1.0 | 400590 | misjoc | Small crowd cheering | https://freesound.org/people/misjoc/sounds/400590/ |
| ol_small_crowd_laughing | Small Crowd Laughing | comedy | CC0-1.0 | 138112 | snakebarney | Small Crowd Laughing | https://freesound.org/people/snakebarney/sounds/138112/ |
| ol_snare_rimshot | Snare Rimshot | comedy | CC0-1.0 | 82281 | KEVOY | acoustic snare rimshot.wav | https://freesound.org/people/KEVOY/sounds/82281/ |
| ol_snare_roll | Snare Roll | comedy | CC0-1.0 | 77305 | bigjoedrummer | buzz roll.wav | https://freesound.org/people/bigjoedrummer/sounds/77305/ |
| ol_snore | Snore | comedy | CC0-1.0 | 108519 | bsmacbride | Fast Snore .wav | https://freesound.org/people/bsmacbride/sounds/108519/ |
| ol_surprised_wow | Surprised Wow | comedy | CC0-1.0 | 323438 | Alivvie | wow/whoa | https://freesound.org/people/Alivvie/sounds/323438/ |
| ol_throat_clear | Throat Clear | comedy | CC0-1.0 | 151921 | carroll27 | Clearing throat.aif | https://freesound.org/people/carroll27/sounds/151921/ |
| ol_tongue_click | Tongue Click | comedy | CC0-1.0 | 262301 | boulderbuff64 | tongue_click.wav | https://freesound.org/people/boulderbuff64/sounds/262301/ |
| ol_vinyl_scratch | Vinyl Scratch | comedy | CC0-1.0 | 71853 | ludvique | record_scratch.wav | https://freesound.org/people/ludvique/sounds/71853/ |
| ol_yeehaw | Yeehaw | comedy | CC0-1.0 | 845920 | Dandertuts | Yeehaw! | https://freesound.org/people/Dandertuts/sounds/845920/ |
| ol_yes_shout | Yes Shout | comedy | CC0-1.0 | 353103 | musamdu | Girl Screams "Yes!" | https://freesound.org/people/musamdu/sounds/353103/ |
| ol_book_page_flip | Book Page Flip | ui | CC0-1.0 | 466375 | carlerichudon10 | Page flipping.wav | https://freesound.org/people/carlerichudon10/sounds/466375/ |
| ol_breaker_switch | Breaker Switch | ui | CC0-1.0 | 404049 | Deathscyp | Breaker-1.wav | https://freesound.org/people/Deathscyp/sounds/404049/ |
| ol_button_click | Button Click | ui | CC0-1.0 | 622060 | rydra_wong | button click | https://freesound.org/people/rydra_wong/sounds/622060/ |
| ol_cabinet_door_close | Cabinet Door Close | ui | CC0-1.0 | 433587 | jackthemurray | Cabinet Door Close | https://freesound.org/people/jackthemurray/sounds/433587/ |
| ol_camera_beep | Camera Beep | ui | CC0-1.0 | 177287 | finestship | focus_01_copy_end.aif | https://freesound.org/people/finestship/sounds/177287/ |
| ol_camera_click | Camera Click | ui | CC0-1.0 | 167556 | mmaruska | Nice Camera click.wav | https://freesound.org/people/mmaruska/sounds/167556/ |
| ol_cardboard_box_open | Cardboard Box Open | ui | CC0-1.0 | 364740 | newagesoup | open-cardboard-box-compartment.wav | https://freesound.org/people/newagesoup/sounds/364740/ |
| ol_chair_drag | Chair Drag | ui | CC0-1.0 | 232241 | lezaarth | chair4.wav | https://freesound.org/people/lezaarth/sounds/232241/ |
| ol_clothes_rustle | Clothes Rustle | ui | CC0-1.0 | 334219 | WasabiWielder | Clothes Rustling 1 | https://freesound.org/people/WasabiWielder/sounds/334219/ |
| ol_coin_clink | Coin Clink | ui | CC0-1.0 | 19778 | jmaimarc | coindrop1.wav | https://freesound.org/people/jmaimarc/sounds/19778/ |
| ol_coin_spin | Coin Spin | ui | CC0-1.0 | 537898 | belanhud | Coin Spin 1.mp3 | https://freesound.org/people/belanhud/sounds/537898/ |
| ol_cup_on_saucer | Cup on Saucer | ui | CC0-1.0 | 568757 | bowlingballout | Cup and Saucer | https://freesound.org/people/bowlingballout/sounds/568757/ |
| ol_door_knock | Door Knock | ui | CC0-1.0 | 194365 | Macif | Door knocking (Angry).wav | https://freesound.org/people/Macif/sounds/194365/ |
| ol_door_opening | Door Opening | ui | CC0-1.0 | 15419 | pagancow | dorm door opening.wav | https://freesound.org/people/pagancow/sounds/15419/ |
| ol_duct_tape_rip | Duct Tape Rip | ui | CC0-1.0 | 245198 | AlaskaRobotics | duct tape tear rip | https://freesound.org/people/AlaskaRobotics/sounds/245198/ |
| ol_error_buzz | Error Buzz | ui | CC0-1.0 | 242503 | GabrielAraujo | Failure/wrong action.wav | https://freesound.org/people/GabrielAraujo/sounds/242503/ |
| ol_footsteps_in_icy_snow | Footsteps in Icy Snow | ui | CC0-1.0 | 181497 | max_b_jo | Footstep_Snow4 | https://freesound.org/people/max_b_jo/sounds/181497/ |
| ol_footsteps_on_gravel | Footsteps on Gravel | ui | CC0-1.0 | 521588 | Fission9 | Hiking Boot Footsteps on Gravel | https://freesound.org/people/Fission9/sounds/521588/ |
| ol_high_heels_footsteps | High Heels Footsteps | ui | CC0-1.0 | 117608 | mefrancis13 | High Heels on Wooden Floor | https://freesound.org/people/mefrancis13/sounds/117608/ |
| ol_keyboard_typing | Keyboard Typing | ui | CC0-1.0 | 192069 | deleted_user_2902138 | keyboard_writing | https://freesound.org/people/deleted_user_2902138/sounds/192069/ |
| ol_keys_jingle | Keys Jingle | ui | CC0-1.0 | 68139 | jrssandoval | keys jingle.wav | https://freesound.org/people/jrssandoval/sounds/68139/ |
| ol_locked_door_handle | Locked Door Handle | ui | CC0-1.0 | 321087 | BenjaminNelan | Door Locked | https://freesound.org/people/BenjaminNelan/sounds/321087/ |
| ol_metal_gate_open | Metal Gate Open | ui | CC0-1.0 | 682776 | thomasanthony321 | Metal gate opening.WAV | https://freesound.org/people/thomasanthony321/sounds/682776/ |
| ol_old_phone_hang_up | Old Phone Hang Up | ui | CC0-1.0 | 556496 | cookies+policy | Rotary Phone Handpiece Soft | https://freesound.org/people/cookies+policy/sounds/556496/ |
| ol_opening_drawer | Opening Drawer | ui | CC0-1.0 | 426769 | cMilan | Drawer OPEN.wav | https://freesound.org/people/cMilan/sounds/426769/ |
| ol_paper_crumple | Paper Crumple | ui | CC0-1.0 | 197179 | razrox | Paper Crumpled 001 | https://freesound.org/people/razrox/sounds/197179/ |
| ol_pencil_writing | Pencil Writing | ui | CC0-1.0 | 82610 | indigosierra | scribble.mp3 | https://freesound.org/people/indigosierra/sounds/82610/ |
| ol_plate_with_cutlery | Plate with Cutlery | ui | CC0-1.0 | 275585 | hinzebeat | plate with cutlery.wav | https://freesound.org/people/hinzebeat/sounds/275585/ |
| ol_pouring_water | Pouring Water | ui | CC0-1.0 | 319963 | bart1234567 | pouring water 2015.wav | https://freesound.org/people/bart1234567/sounds/319963/ |
| ol_projector_button | Projector Button | ui | CC0-1.0 | 254713 | GreekIrish | Projector Button Push.wav | https://freesound.org/people/GreekIrish/sounds/254713/ |
| ol_race_start | Race Start | ui | CC0-1.0 | 231277 | steel2008 | Race Start Ready go | https://freesound.org/people/steel2008/sounds/231277/ |
| ol_ratchet_spin | Ratchet Spin | ui | CC0-1.0 | 139001 | jhka | Revolver Chamber Spin (Ratchet Sound) | https://freesound.org/people/jhka/sounds/139001/ |
| ol_rubber_stamp | Rubber Stamp | ui | CC0-1.0 | 362624 | kermite607 | Stamp | https://freesound.org/people/kermite607/sounds/362624/ |
| ol_running_on_wood | Running on Wood | ui | CC0-1.0 | 459965 | florianreichelt | Footsteps while running on wood | https://freesound.org/people/florianreichelt/sounds/459965/ |
| ol_scissors_snip | Scissors Snip | ui | CC0-1.0 | 272035 | aldenroth2 | Scissors Cutting Paper | https://freesound.org/people/aldenroth2/sounds/272035/ |
| ol_shutter_burst | Shutter Burst | ui | CC0-1.0 | 841833 | Robo9418 | Camera Shutter Burst | https://freesound.org/people/Robo9418/sounds/841833/ |
| ol_soft_tap | Soft Tap | ui | CC0-1.0 | 138476 | JustInvoke | Step/Tap | https://freesound.org/people/JustInvoke/sounds/138476/ |
| ol_spray_can | Spray Can | ui | CC0-1.0 | 436774 | Kiyoshiakira | spray can.wav | https://freesound.org/people/Kiyoshiakira/sounds/436774/ |
| ol_stapler | Stapler | ui | CC0-1.0 | 331155 | starinatwalls | Stapling machine.wav | https://freesound.org/people/starinatwalls/sounds/331155/ |
| ol_success_chime | Success Chime | ui | CC0-1.0 | 242501 | GabrielAraujo | Powerup/success.wav | https://freesound.org/people/GabrielAraujo/sounds/242501/ |
| ol_typewriter_return | Typewriter Return | ui | CC0-1.0 | 345955 | knufds | Typewriter bell & carriage reset | https://freesound.org/people/knufds/sounds/345955/ |
| ol_velcro_rip | Velcro Rip | ui | CC0-1.0 | 267713 | WeeJee_vdH | Velcro | https://freesound.org/people/WeeJee_vdH/sounds/267713/ |
| ol_window_open | Window Open | ui | CC0-1.0 | 437636 | SamuelGremaud | WINDOW OPENING | https://freesound.org/people/SamuelGremaud/sounds/437636/ |
| ol_wooden_drawer_open | Wooden Drawer Open | ui | CC0-1.0 | 486081 | Nox_Sound | Foley_Furniture_Drawer_Wood_Open.wav | https://freesound.org/people/Nox_Sound/sounds/486081/ |
| ol_zipper | Zipper | ui | CC0-1.0 | 51176 | RutgerMuller | Zipper Unzip 3 (Slow) .wav | https://freesound.org/people/RutgerMuller/sounds/51176/ |
| ol_arcade_game_over | Arcade Game Over | game | CC0-1.0 | 382310 | Mountain_Man | Game Over Arcade | https://freesound.org/people/Mountain_Man/sounds/382310/ |
| ol_basketball_backboard | Basketball Backboard | game | CC0-1.0 | 324247 | PerMagnusLindborg | Basketball backboard.wav | https://freesound.org/people/PerMagnusLindborg/sounds/324247/ |
| ol_card_flip | Card Flip | game | CC0-1.0 | 84322 | Splashdust | flipCard.wav | https://freesound.org/people/Splashdust/sounds/84322/ |
| ol_chess_piece_bounce | Chess Piece Bounce | game | CC0-1.0 | 646781 | pbimal | chess-piece-bounce.ogg | https://freesound.org/people/pbimal/sounds/646781/ |
| ol_coin_bag_shake | Coin Bag Shake | game | CC0-1.0 | 565700 | ralph.whitehead | Coin Bag Jangling Shake.wav | https://freesound.org/people/ralph.whitehead/sounds/565700/ |
| ol_coin_pickup | Coin Pickup | game | CC0-1.0 | 347174 | Davidsraba | Coin Pickup Sound V 0.2 | https://freesound.org/people/Davidsraba/sounds/347174/ |
| ol_dice_roll | Dice Roll | game | CC0-1.0 | 177208 | joanneneedsthesound | Dice Rolling - Dungeon and Dragons | https://freesound.org/people/joanneneedsthesound/sounds/177208/ |
| ol_dice_shake | Dice Shake | game | CC0-1.0 | 529816 | mackxd | dice_shake.wav | https://freesound.org/people/mackxd/sounds/529816/ |
| ol_domino_fall | Domino Fall | game | CC0-1.0 | 326470 | miekyj | Dominos OWI.wav | https://freesound.org/people/miekyj/sounds/326470/ |
| ol_game_over_sound | Game Over Sound | game | CC0-1.0 | 133283 | Leszek_Szary | game over | https://freesound.org/people/Leszek_Szary/sounds/133283/ |
| ol_hit_marker | Hit Marker | game | CC0-1.0 | 322640 | aruscio28 | Hitmarker Sound Effect.mp3 | https://freesound.org/people/aruscio28/sounds/322640/ |
| ol_level_complete | Level Complete | game | CC0-1.0 | 133284 | Leszek_Szary | level completed | https://freesound.org/people/Leszek_Szary/sounds/133284/ |
| ol_life_lost | Life Lost | game | CC0-1.0 | 159408 | noirenex | Life Lost Game Over | https://freesound.org/people/noirenex/sounds/159408/ |
| ol_metal_wheel_spin | Metal Wheel Spin | game | CC0-1.0 | 682157 | HenKonen | Metallic Wheel Spinning.wav | https://freesound.org/people/HenKonen/sounds/682157/ |
| ol_pinball_bells | Pinball Bells | game | CC0-1.0 | 72571 | relwin | aztec_pinball.wav | https://freesound.org/people/relwin/sounds/72571/ |
| ol_pinball_hit_ping | Pinball Hit Ping | game | CC0-1.0 | 441843 | Yarmonics | AH_3 pinball hit ping.wav | https://freesound.org/people/Yarmonics/sounds/441843/ |
| ol_power_up | Power Up | game | CC0-1.0 | 220173 | GameAudio | Spacey 1up/Power up | https://freesound.org/people/GameAudio/sounds/220173/ |
| ol_power_up_chime | Power Up Chime | game | CC0-1.0 | 198784 | Cman634 | Jump sound or Power Up sound | https://freesound.org/people/Cman634/sounds/198784/ |
| ol_riffle_card_shuffle | Riffle Card Shuffle | game | CC0-1.0 | 256508 | Kodack | Riffle Card Shuffle | https://freesound.org/people/Kodack/sounds/256508/ |
| ol_roulette_spin | Roulette Spin | game | CC0-1.0 | 709621 | poenia | Casino_RouletteSound_EndSpiner | https://freesound.org/people/poenia/sounds/709621/ |
| ol_rubik_cube_turn | Rubik Cube Turn | game | CC0-1.0 | 486578 | SpaceJoe | Rubik Cube Turn - 25 | https://freesound.org/people/SpaceJoe/sounds/486578/ |
| ol_slot_machine_coin_drop | Slot Machine Coin Drop | game | CC0-1.0 | 839951 | KerDwyn | slot machine payout-small_gleep | https://freesound.org/people/KerDwyn/sounds/839951/ |
| ol_slot_machine_payout | Slot Machine Payout | game | CC0-1.0 | 361346 | jack126guy | slot machine payout.wav | https://freesound.org/people/jack126guy/sounds/361346/ |
| ol_treasure_chest_open | Treasure Chest Open | game | CC0-1.0 | 771164 | steprock | Treasure Chest Open | https://freesound.org/people/steprock/sounds/771164/ |
| ol_unlocking_door_with_key | Unlocking Door with Key | game | CC0-1.0 | 187341 | baidonovan | Unlocking Door with Key.wav | https://freesound.org/people/baidonovan/sounds/187341/ |
| ol_victory_stinger | Victory Stinger | game | CC0-1.0 | 249524 | PearceWilsonKing | Badass Victory | https://freesound.org/people/PearceWilsonKing/sounds/249524/ |
| ol_alien_twinkle | Alien Twinkle | magic | CC0-1.0 | 569404 | EntoClash | Sci-fi twinkle.wav | https://freesound.org/people/EntoClash/sounds/569404/ |
| ol_angelic_shimmer | Angelic Shimmer | magic | CC0-1.0 | 61521 | hjohnl | Final angelic sound.wav | https://freesound.org/people/hjohnl/sounds/61521/ |
| ol_celtic_harp_glissando | Celtic Harp Glissando | magic | CC0-1.0 | 580694 | SlippinOnSlime | Gliss celtic harp.wav | https://freesound.org/people/SlippinOnSlime/sounds/580694/ |
| ol_crystal_chandelier | Crystal Chandelier | magic | CC0-1.0 | 84526 | Andreas.Mustola | 0005_Crystal Lamp with Swing Front.wav | https://freesound.org/people/Andreas.Mustola/sounds/84526/ |
| ol_crystal_collect | Crystal Collect | magic | CC0-1.0 | 592346 | axilirate | Collect Crystal | https://freesound.org/people/axilirate/sounds/592346/ |
| ol_dragon_roar | Dragon Roar | magic | CC0-1.0 | 85568 | JoelAudio | DRAGON_ROAR.wav | https://freesound.org/people/JoelAudio/sounds/85568/ |
| ol_electric_zap | Electric Zap | magic | CC0-1.0 | 136542 | JoelAudio | ELECTRIC_ZAP_001.wav | https://freesound.org/people/JoelAudio/sounds/136542/ |
| ol_fairy_dust_spell | Fairy Dust Spell | magic | CC0-1.0 | 683323 | zazz.sound.design | Magic Spell Fairy Dust | https://freesound.org/people/zazz.sound.design/sounds/683323/ |
| ol_fairy_flyby | Fairy Flyby | magic | CC0-1.0 | 148047 | timgormly | Fairy FlyBy 2.aif | https://freesound.org/people/timgormly/sounds/148047/ |
| ol_four_tone_chime_up | Four Tone Chime Up | magic | CC0-1.0 | 370182 | mpaol2023 | 4-tone chime UP | https://freesound.org/people/mpaol2023/sounds/370182/ |
| ol_healing_glow | Healing Glow | magic | CC0-1.0 | 562292 | colorsCrimsonTears | Heal - Rpg | https://freesound.org/people/colorsCrimsonTears/sounds/562292/ |
| ol_item_sparkle | Item Sparkle | magic | CC0-1.0 | 545238 | Mr._Fritz_ | Item Sparkle | https://freesound.org/people/Mr._Fritz_/sounds/545238/ |
| ol_magic_spell | Magic Spell | magic | CC0-1.0 | 659762 | LilMati | Magic Spell 05 Remastered.wav | https://freesound.org/people/LilMati/sounds/659762/ |
| ol_monster_growl | Monster Growl | magic | CC0-1.0 | 171178 | yatoimtop | MonsterGrowl.mp3 | https://freesound.org/people/yatoimtop/sounds/171178/ |
| ol_poof_of_smoke | Poof of Smoke | magic | CC0-1.0 | 208111 | Planman | Poof of Smoke | https://freesound.org/people/Planman/sounds/208111/ |
| ol_portal_jump | Portal Jump | magic | CC0-1.0 | 494484 | Vic5555 | Portal Phase Jump.wav | https://freesound.org/people/Vic5555/sounds/494484/ |
| ol_potion_bubbles | Potion Bubbles | magic | CC0-1.0 | 540074 | magnuswaker | Potion Bubbles | https://freesound.org/people/magnuswaker/sounds/540074/ |
| ol_potion_drink | Potion Drink | magic | CC0-1.0 | 574077 | ValentinPetiteau | Potion - drink - swallow.wav | https://freesound.org/people/ValentinPetiteau/sounds/574077/ |
| ol_shimmering_success | Shimmering Success | magic | CC0-1.0 | 648212 | Philip_Berger | Ui sounds - Shimmering success | https://freesound.org/people/Philip_Berger/sounds/648212/ |
| ol_space_morph | Space Morph | magic | CC0-1.0 | 220209 | GameAudio | teleport space morph | https://freesound.org/people/GameAudio/sounds/220209/ |
| ol_sparkle_burst | Sparkle Burst | magic | CC0-1.0 | 715067 | SkySpeira | achievement-sparkle | https://freesound.org/people/SkySpeira/sounds/715067/ |
| ol_spell_cast | Spell Cast | magic | CC0-1.0 | 455341 | russscott1 | Spellcast | https://freesound.org/people/russscott1/sounds/455341/ |
| ol_teleport | Teleport | magic | CC0-1.0 | 150950 | outroelison | teleport.mp3 | https://freesound.org/people/outroelison/sounds/150950/ |
| ol_wind_chime | Wind Chime | magic | CC0-1.0 | 169855 | GnoteSoundz | Wind Chime (G-003) +.wav | https://freesound.org/people/GnoteSoundz/sounds/169855/ |
| ol_bear_growl | Bear Growl | animals | CC0-1.0 | 763026 | celldroid | Bear Angry Growl | https://freesound.org/people/celldroid/sounds/763026/ |
| ol_bee_buzz | Bee Buzz | animals | CC0-1.0 | 481647 | JonCon_Library | Bee Buzzing | https://freesound.org/people/JonCon_Library/sounds/481647/ |
| ol_birds_chirping | Birds Chirping | animals | CC0-1.0 | 182502 | swiftoid | Birds Chirping 02 | https://freesound.org/people/swiftoid/sounds/182502/ |
| ol_cat_hiss | Cat Hiss | animals | CC0-1.0 | 146960 | Zabuhailo | catHisses.wav | https://freesound.org/people/Zabuhailo/sounds/146960/ |
| ol_cat_meow | Cat Meow | animals | CC0-1.0 | 333916 | lextrack | Cat Meowing | https://freesound.org/people/lextrack/sounds/333916/ |
| ol_chicken_cluck | Chicken Cluck | animals | CC0-1.0 | 668804 | MBPL | Chicken clucking 2 | https://freesound.org/people/MBPL/sounds/668804/ |
| ol_cow_moo | Cow Moo | animals | CC0-1.0 | 401636 | Mystikuum | cows_mooing_mono_4824.wav | https://freesound.org/people/Mystikuum/sounds/401636/ |
| ol_cricket_chirps | Cricket Chirps | animals | CC0-1.0 | 400663 | Sojan | Cricket Chirp | https://freesound.org/people/Sojan/sounds/400663/ |
| ol_crow_caw | Crow Caw | animals | CC0-1.0 | 361470 | Jofae | Crow Caw | https://freesound.org/people/Jofae/sounds/361470/ |
| ol_dog_bark | Dog Bark | animals | CC0-1.0 | 386766 | ken788 | Dog_Barking.wav | https://freesound.org/people/ken788/sounds/386766/ |
| ol_dog_growl | Dog Growl | animals | CC0-1.0 | 625500 | abhisheky948 | Animal Dog Growl 01.wav | https://freesound.org/people/abhisheky948/sounds/625500/ |
| ol_donkey_bray | Donkey Bray | animals | CC0-1.0 | 773007 | klausklaerwerk | Donkey on a meadow | https://freesound.org/people/klausklaerwerk/sounds/773007/ |
| ol_donkey_sneeze | Donkey Sneeze | animals | CC0-1.0 | 233131 | JarredGibb | Donkey - Sneeze 1 - 96kHz.wav | https://freesound.org/people/JarredGibb/sounds/233131/ |
| ol_duck_quack | Duck Quack | animals | CC0-1.0 | 418509 | Mikes-MultiMedia | single quack from a duck | https://freesound.org/people/Mikes-MultiMedia/sounds/418509/ |
| ol_elephant_trumpet | Elephant Trumpet | animals | CC0-1.0 | 527845 | D.jones | Elephant Trumpets Growls.flac | https://freesound.org/people/D.jones/sounds/527845/ |
| ol_frog_croak | Frog Croak | animals | CC0-1.0 | 354132 | betterchinese | Frog croaking sound effect | https://freesound.org/people/betterchinese/sounds/354132/ |
| ol_goat_bleat | Goat Bleat | animals | CC0-1.0 | 581240 | Kinoton | Single Goat Bleating 2x | https://freesound.org/people/Kinoton/sounds/581240/ |
| ol_guinea_pig_squeak | Guinea Pig Squeak | animals | CC0-1.0 | 800274 | SecureSubset | Mouse Rodent Squeak Whistle | https://freesound.org/people/SecureSubset/sounds/800274/ |
| ol_horse_neigh | Horse Neigh | animals | CC0-1.0 | 269571 | shadoWisp | horse neigh shortened.wav | https://freesound.org/people/shadoWisp/sounds/269571/ |
| ol_horse_snort | Horse Snort | animals | CC0-1.0 | 475483 | o_ciz | Horse(snort)_3.wav | https://freesound.org/people/o_ciz/sounds/475483/ |
| ol_owl_hoot | Owl Hoot | animals | CC0-1.0 | 398734 | Anthousai | owl.wav | https://freesound.org/people/Anthousai/sounds/398734/ |
| ol_parrot_squawk | Parrot Squawk | animals | CC0-1.0 | 377532 | 13FPanska_Machacova_Petra | Parrot.wav | https://freesound.org/people/13FPanska_Machacova_Petra/sounds/377532/ |
| ol_pig_oink | Pig Oink | animals | CC0-1.0 | 365141 | gibarroule | Pig Scream Loud Oink | https://freesound.org/people/gibarroule/sounds/365141/ |
| ol_pigeons_flying | Pigeons Flying | animals | CC0-1.0 | 532180 | mcmikai | Pigeons flying | https://freesound.org/people/mcmikai/sounds/532180/ |
| ol_purring_cat | Purring Cat | animals | CC0-1.0 | 412016 | skymary | cat purring and meow | https://freesound.org/people/skymary/sounds/412016/ |
| ol_rooster_crow | Rooster Crow | animals | CC0-1.0 | 43382 | AGFX | Rooster chicken calls_2.wav | https://freesound.org/people/AGFX/sounds/43382/ |
| ol_seagull_cry | Seagull Cry | animals | CC0-1.0 | 263786 | steaq | Seagull single call | https://freesound.org/people/steaq/sounds/263786/ |
| ol_sheep_bleat | Sheep Bleat | animals | CC0-1.0 | 669872 | SergioJbs | bah bala oveja/baa bleat sheep.WAV | https://freesound.org/people/SergioJbs/sounds/669872/ |
| ol_snake_hiss | Snake Hiss | animals | CC0-1.0 | 540162 | schreibsel | Snake hissing.mp3 | https://freesound.org/people/schreibsel/sounds/540162/ |
| ol_turkey_gobble | Turkey Gobble | animals | CC0-1.0 | 233123 | JarredGibb | Turkey - Gobble - 96kHz.wav | https://freesound.org/people/JarredGibb/sounds/233123/ |
| ol_beach_shore | Beach Shore | ambience | CC0-1.0 | 531015 | Noted451 | Ocean Waves.wav | https://freesound.org/people/Noted451/sounds/531015/ |
| ol_blizzard_wind | Blizzard Wind | ambience | CC0-1.0 | 679941 | m0ments | blizzard looped.aif | https://freesound.org/people/m0ments/sounds/679941/ |
| ol_busy_city_traffic | Busy City Traffic | ambience | CC0-1.0 | 319360 | rohanpp786 | 1.MUMBAI TRAFFIC.aif | https://freesound.org/people/rohanpp786/sounds/319360/ |
| ol_city_cafe | City Cafe | ambience | CC0-1.0 | 482990 | priesjensen | People talking at cafe ambience | https://freesound.org/people/priesjensen/sounds/482990/ |
| ol_classroom_murmur | Classroom Murmur | ambience | CC0-1.0 | 258094 | joedeshon | classroom_ambiance.wav | https://freesound.org/people/joedeshon/sounds/258094/ |
| ol_fireplace_crackle | Fireplace Crackle | ambience | CC0-1.0 | 624425 | wwstudioswastaken | Fire_Burning_03.flac | https://freesound.org/people/wwstudioswastaken/sounds/624425/ |
| ol_gentle_creek | Gentle Creek | ambience | CC0-1.0 | 433589 | jackthemurray | Stream River Water Up Close | https://freesound.org/people/jackthemurray/sounds/433589/ |
| ol_harbour_seagulls | Harbour Seagulls | ambience | CC0-1.0 | 208074 | Further_Roman | harbour, seagulls-48k.wav | https://freesound.org/people/Further_Roman/sounds/208074/ |
| ol_heavy_rain | Heavy Rain | ambience | CC0-1.0 | 200272 | jmbphilmes | Rain heavy 2 (rural) | https://freesound.org/people/jmbphilmes/sounds/200272/ |
| ol_moroccan_market | Moroccan Market | ambience | CC0-1.0 | 246406 | felix.blume | Donkeys braying at the market of Assem Souk | https://freesound.org/people/felix.blume/sounds/246406/ |
| ol_night_crickets | Night Crickets | ambience | CC0-1.0 | 129678 | FreethinkerAnon | crickets | https://freesound.org/people/FreethinkerAnon/sounds/129678/ |
| ol_ocean_at_night | Ocean at Night | ambience | CC0-1.0 | 465435 | BonnyOrbit | Ocean beach at night with small waves.wav | https://freesound.org/people/BonnyOrbit/sounds/465435/ |
| ol_office_ambience | Office Ambience | ambience | CC0-1.0 | 108695 | DiArchangeli | Office Ambience.wav | https://freesound.org/people/DiArchangeli/sounds/108695/ |
| ol_open_field_dusk | Open Field Dusk | ambience | CC0-1.0 | 135472 | kvgarlic | SummerOpenFieldDusk.wav | https://freesound.org/people/kvgarlic/sounds/135472/ |
| ol_pool_swimming | Pool Swimming | ambience | CC0-1.0 | 530158 | tbsounddesigns | POOL SWIMMING R-L | https://freesound.org/people/tbsounddesigns/sounds/530158/ |
| ol_rain_on_window | Rain on Window | ambience | CC0-1.0 | 81819 | silencyo | Silencyo_CC_Rain on Window_Reverberant room_Medium Perspective .aif | https://freesound.org/people/silencyo/sounds/81819/ |
| ol_rain_on_a_tent | Rain on a Tent | ambience | CC0-1.0 | 117626 | soundmary | tent - int wind and rain.wav | https://freesound.org/people/soundmary/sounds/117626/ |
| ol_restaurant_ambience | Restaurant Ambience | ambience | CC0-1.0 | 414297 | gusgus26 | Asian Restaurant. wav | https://freesound.org/people/gusgus26/sounds/414297/ |
| ol_river_flow | River Flow | ambience | CC0-1.0 | 349388 | macdaddyno1 | River flow in Okutama.MP3 | https://freesound.org/people/macdaddyno1/sounds/349388/ |
| ol_river_night_frogs | River Night Frogs | ambience | CC0-1.0 | 466955 | felix.blume | Night close to a river, crickets and frogs, bird sometimes. | https://freesound.org/people/felix.blume/sounds/466955/ |
| ol_small_party_chatter | Small Party Chatter | ambience | CC0-1.0 | 138118 | snakebarney | Small Crowd Chatter | https://freesound.org/people/snakebarney/sounds/138118/ |
| ol_soft_wind | Soft Wind | ambience | CC0-1.0 | 454360 | kyles | wind light calm soft breeze deep big gusty.flac | https://freesound.org/people/kyles/sounds/454360/ |
| ol_stadium_crowd | Stadium Crowd | ambience | CC0-1.0 | 274516 | stomachache | Stadium Crowd | https://freesound.org/people/stomachache/sounds/274516/ |
| ol_subway_arrival | Subway Arrival | ambience | CC0-1.0 | 121791 | Manicciola | SUBWAY_01.WAV | https://freesound.org/people/Manicciola/sounds/121791/ |
| ol_thunderstorm | Thunderstorm | ambience | CC0-1.0 | 237729 | FlatHill | Rain and Thunder 4 | https://freesound.org/people/FlatHill/sounds/237729/ |
| ol_train_interior | Train Interior | ambience | CC0-1.0 | 341208 | Yoyodaman234 | train interior ambience 1a | https://freesound.org/people/Yoyodaman234/sounds/341208/ |
| ol_tropical_birds_and_insects | Tropical Birds and Insects | ambience | CC0-1.0 | 423711 | myrinvp | Jungle, Tropical birds and insects | https://freesound.org/people/myrinvp/sounds/423711/ |
| ol_village_morning | Village Morning | ambience | CC0-1.0 | 417635 | aurelien.leveque | Village jungle morning.wav | https://freesound.org/people/aurelien.leveque/sounds/417635/ |
| ol_waterfall | Waterfall | ambience | CC0-1.0 | 321886 | nsmusic | Waterfall | https://freesound.org/people/nsmusic/sounds/321886/ |
| ol_wind_in_trees | Wind in Trees | ambience | CC0-1.0 | 538197 | HighPeakEmma | Wind in the Trees with Birds.m4a | https://freesound.org/people/HighPeakEmma/sounds/538197/ |
