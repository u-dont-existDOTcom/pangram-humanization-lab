# readings of 28 Dec, 12:10 to 12:45 UTC: Human % and history id by place in the list
import json
H = 'https://www.pangram.com/history/'
A = {77: '''0 5e90ae3b-050f-4491-ad9c-eb72528f5efa
12 b6983bcc-f189-4621-b6b5-64bea83173e8
0 4b13a172-269a-44c0-a631-bc48265095b9
12 cfc80347-ae58-4e1d-8a52-132a30717c31
96 3ecbaa4a-9b1b-47b0-8b9d-d2fd3df1a5e1
100 e6d3f6db-3976-47d2-a559-94c320d2668c
100 343e21e3-88ca-4748-a31f-732b8589e96d
74 9d620770-dab4-4e50-845b-42f6b805d101
54 42a3c62e-d817-4769-b07c-f45188b21df2
16 7939c0c9-ffa7-4bd4-b00e-01c75438867d
0 6dda8b02-849f-4ab4-a8fc-007f41dda8f3
68 5d1d6f34-fc3d-4528-ab9d-e65b6c783d93''',
79: '''0 6510eb30-787d-423c-b843-ccb5039d87e7
13 d8ea381f-74d5-497e-af98-c7e200fbb871
36 6f43d0b6-cb5b-42f8-9cd2-a01e71c4fe8d
0 8e769ac5-63c0-49f1-93ed-7092f1e2bdfc
0 a5eb239d-c305-4d6c-b883-1ad9f7084390
100 23c64bf4-a47b-4f6c-b4f0-e0b19e610c01
100 ab642824-599f-46f3-9b48-a3ed2d9e4a0b
18 270e95a0-113a-4198-b978-59d70e879e68
100 ab6c50dd-3c33-4935-933d-3415c763a99f
0 afef7204-b245-45df-b4e8-ed4ea34cbda2
37 aa765dd8-c09f-44e8-82c1-25df858f5e54
0 53cf1a03-4863-49b2-bcaa-6bafcffb8e18
0 32d467bd-772d-4dec-ba43-fd8ea880f6d8
47 455fa735-2d49-466d-a8e6-38cf0cacd7e7
0 58fb1156-7b73-4393-aa50-85ba1af7b4ac
0 edeaeb90-6ec5-4c6a-b591-840f2941a0c9
0 262fa5ea-ae75-4e0d-87b7-7e2d8c3d2ba9
0 d3815979-a10a-4458-9496-cefbf33d10b9
0 fce974dd-12c9-44de-b0ca-b2acb603c7ae
18 8ff5b9ac-59c9-40c5-8c67-10cd0d2854de
45 244f5894-4725-4a03-a7df-7c2a0f1476a5
0 6dea6c30-803e-4517-b38c-59b2988e4f2f
0 aeffdee1-a485-4340-a004-f7260b31e317
0 670fecba-50de-4816-8a7e-5da845de7cbb''',
78: '''0 2875d783-2a8c-4d5a-b12c-5771043425f8
100 5189daaa-2652-43e3-a377-8da6ea132dff
100 d0653104-cc2d-4958-a465-9dc3df84825b
0 dd17dd2b-9b73-4bf4-9bb6-9351918ed371
100 71a99b06-259a-4c1b-b75c-8cfc600e1b6e
15 81a1f7ef-a6bf-4965-89bf-71fdb09e429a
100 3b21d740-bbe6-4e0b-b1f0-9ece1fb661c0
0 2232c91d-6220-4386-be31-688886ee2d75
53 7fbb074b-e5a0-4ece-b745-b83ed0b0781d
35 abfd181e-45e9-42c5-aa4a-075ebd78f044
0 57fd64c8-d3f1-450b-8598-fe9d5c5bfbb5
70 5e9a8c95-9b17-4873-bc47-5eaaf7c01768
0 d940808f-64c2-4b0f-ac5b-39298763f6d2
100 7a3744e4-54df-42e1-85c0-2ed16ce447ec
0 64a42705-7b46-4a81-9d67-3331220d9f86
57 bbf4ae8c-ff1e-430e-b4f1-8873e5d64895
100 7f1e6cca-96df-416e-afe2-2eb302764ae1
0 5d099171-a33f-458a-b8e8-0eee78a3ab2c
72 15ccd7fb-a3e2-4ccc-8fb9-6cef2ea89bb3
45 0204d209-8243-4485-a645-87626f37b3c0
47 8543d0c0-a8b3-4fad-b9fb-550f5148e03b
44 ae5abbf8-fa00-43a3-8dd6-f4d7bf371369
52 08c8cc09-21f6-4875-a67a-884f225d7845
0 dc11a7bb-8db1-40b2-afec-def28c9fa48b
0 98cf8235-105c-4a65-b1b8-2a5eb22e195e
63 f2ee3e2a-32ba-44fe-9466-ea22aae03483
49 38f4e7dc-3e09-4f0f-9c38-7bbd4590525b
0 96bea541-710e-4e85-868a-70f81b4b7629'''}
Y, L = {}, {}
for n, s in A.items():
    K = list(json.load(open('checks%d.json' % n)))
    for k, l in zip(K, s.split('\n')): p, u = l.split(); Y[k] = int(p); L[k] = H + u
X = json.load(open('read79-more.json')) if __import__('os').path.exists('read79-more.json') else {}
for k, (p, u) in X.items(): Y[k] = p; L[k] = H + u
json.dump(Y, open('read79.json', 'w'), indent=0); json.dump(L, open('links79.json', 'w'), indent=0); print(len(Y))
