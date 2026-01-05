import os
from telethon import TelegramClient
from telethon.sessions import StringSession
import asyncio

api_id = int(os.getenv("API_ID", "0"))
api_hash = os.getenv("API_HASH", "API_HASH_HERE")
session_string = os.getenv("SESSION", "1BJWap1wBuxDOgxhfUguxXuWr79Wy5sWdwHjvjEFa6ek8SY_8OBRs08dYOhGtUakqCr2sotbvqV3NoHTlsHHmpuKxfH5U4Z20IMkBd3a71M3sPbHWxRSsfqSAJ7QgPlT8qBlnKDa1y6M_QQF92sIw2o613hod-fW3BcCdcUAAnB1m-vwF_Opvql1JbHZ1Efq9CMFr8U9wSOGyfkHX2DmdUMIC1xsq8zfltSJx-SdZjDHps9s31UMMw0tVmn2JZ-XgqO_IH485fboAAT5Q3KMxYJcNMDDCR7QMAQ25pNwr0CPr7RQKhORjh_ONk3Q54ntbW-MDPxlVptSPOzYWAPt9Ts-Mg23C8rs=")
group_link = os.getenv("GROUP_LINK", "")

if not api_id or not api_hash or not session_string or not group_link:
    print("⚠️ المتغيرات غير مكتملة، تأكد من إضافتها في الموقع")
else:
    client = TelegramClient(
        StringSession(session_string),
        api_id,
        api_hash
    )

    sent_ids = set()

    async def main():
        await client.start()
        print("✅ تم تسجيل الدخول")

        saved = await client.get_entity("me")
        group = await client.get_entity(group_link)

        print("🚀 بدأ نقل الفيديوهات...")

        while True:
            try:
                async for msg in client.iter_messages(saved, reverse=True):
                    if not msg.video:
                        continue
                    if msg.id in sent_ids:
                        continue

                    await client.send_file(group, msg.video, caption=msg.text or "")
                    sent_ids.add(msg.id)

                    await asyncio.sleep(10)

                await asyncio.sleep(30)

            except Exception as e:
                print(f"⚠️ خطأ: {e}")
                await asyncio.sleep(15)

    client.loop.run_until_complete(main())
