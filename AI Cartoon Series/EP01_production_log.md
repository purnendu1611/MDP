# Episode 1 production log

- Final video (184 s, 1920x1080 from 768p clips): https://assets.vidiq.com/compositions/a62ae50b-3a5a-4cc7-b468-b3ffd51c8633/v85jzm0kef7er2qu75sq8smg.mp4
- 15 s sample: https://assets.vidiq.com/compositions/a62ae50b-3a5a-4cc7-b468-b3ffd51c8633/o0r3osscleyioomyw96kzo76.mp4
- Model: MiniMax H3 768p | Narrator voice: Raju (Hindi) | Narration placed per line, subtitles as text overlays

## vidIQ clip job per scene
```
S1 job_8771ffd4-1a1d-434b-8be4-18d75ddf3045 6 narr=sample(5f387712)
S2 job_24ca58b6-a561-4315-b40b-36f169d56648 5 cam
S3 job_0f9f6830-98cf-4ff6-b9ee-65770e71262a 5 cam
S4 job_4d7cfe8f-438e-4374-8ff6-541b617984e7 5 cam
S5 job_e0e67279-9957-4f2f-81d3-55446f8ef769 6 cam
S6 PENDING (AI circle, needs extra voice line)
S7 job_0b329249-7ddb-42e5-b9ef-bbbf5e1d606e 6 line0
S8 job_e119ac90-2a4c-48c3-9a9b-9719fee2e268 7 line1
S9 job_87977daf-45ec-4e4a-8a0b-7c5f1204f6c0 5 cam
S10 job_04092193-80c0-4f3c-a91b-f92ef9c5f4c5 5 cam
S11 job_e1b3e81c-3cbb-47eb-b398-edab0bde3d4d 8 line2
S12 job_f5f9c610-3a13-4a22-b4aa-598a0a41d0f9 7 line3
S13 job_62333175-32a6-4606-b367-01931a169900 5 cam
S14 job_8d90c17c-d16a-4a0a-9f7c-b2f7e97b5836 9 line4
S15 job_633275b3-fa92-448f-bcb5-31af93dc0f66 5 cam
S16 job_3c4ba848-115b-496f-8707-3ae175d21629 9 line5
S17 job_c3dc6ef6-cc34-405e-8017-89540bb661b8 8 line6
S18 job_43c9200f-9b7d-4d9d-aa05-3e0da2234ddf 8 line7
S19 job_9e62242c-7f0a-46f9-b509-28bdcb590266 10 line8
S20 job_7943c284-9819-45a8-aaef-b47cfa9f9bee 5 cam
S21 job_b7ecd7da-cb7c-4cbb-919d-e7225c8be324 10 line9
S22 job_df953b60-362e-4850-b2e4-185697796137 5 cam
S23 job_070b649c-912a-442e-b86a-4966ce9a64be 10 line10
S24 job_b1fcf4cd-71f9-45b8-beb8-27f78b1daecd 10 line11
S25 job_dd58c137-28f6-41bc-9f2f-1a23ff76793d 11 line12
S26 PENDING 8 line13
COMPOSE job_444b0956-1788-46e6-8b5c-5cd09763df65; S6 job_02b7f356-5a26-4fe1-ad5c-d6ac4442fdd8; S26 job_ef734657-5771-4c41-989e-83e5ed3e80fd
```

## v2 (story-first, current version)
- Final video (106 s, 1920x1080 from 768p clips, no burned-in text): https://assets.vidiq.com/compositions/a62ae50b-3a5a-4cc7-b468-b3ffd51c8633/bzcc5aoakmnuhjxbqvurugbx.mp4
- Character reference image (passed to every shot): https://ai-thumbnails.s3.amazonaws.com/editor/a62ae50b-3a5a-4cc7-b468-b3ffd51c8633/2f194058-9d5d-4b3d-9a26-724431d1f276.jpeg
- Model: MiniMax H3 768p with the reference image; dialogue voiced inside each clip for lip sync
- Captions: scripts/EP01_v2_captions.srt (upload to YouTube as subtitles)

```
Shot1  job_b71aa3f8-ac8f-4917-b0bc-6f04ae41b811
Shot2  job_dc3b1067-f008-424b-84eb-b134ec9dd565
Shot3  job_3981a2b1-d65d-4a7e-a1b0-ada0ae69c227
Shot4  job_b6d552c0-bfdd-42d2-8e2c-8507e573efe1
Shot5  job_b065bd6a-a353-4042-a40b-ce05bb6d6510
Shot6  job_9cba2c75-f9a4-4c67-adfd-b2549c2b0539
Shot7  job_d09d425c-0bc2-433e-a857-a83a40d7e1fd
Shot8  job_f729398d-8db4-48e7-9875-8c900c1f87f3
Shot9  job_56ab737a-482d-43d1-a576-9f92ea7b783d
Shot10 job_e1ab8bf0-4916-4254-83ef-334d5f110533
Shot11 job_7aa75b19-1300-41b0-b034-e35891c4a6fb
Shot12 job_3ad0683b-a144-48f2-9188-c16913a88981
Shot13 job_7481e17f-896d-4796-8133-a8dba0353bb5
Compose job_ce0990e4-93d4-48e1-b0d6-a94601366630
```
