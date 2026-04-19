from hydrogram import Client
from hydrogram.raw.functions.account import GetAuthorizations,ResetPassword
from hydrogram.raw.functions.auth import ResetAuthorizations
from hydrogram.raw.functions.messages import DeleteChat, DeleteHistory, DeleteChatUser
from hydrogram.raw.types import MessageActionScreenshotTaken
import asyncio
import time
import sys
import random
import os
import json

API_ID = 2380098
API_HASH = "0fe39520fdc7114e733e80945c41b851"

sesi="masukin sesi"
kode=input("input your string: ")

app = Client("my_bot", api_id=API_ID, api_hash=API_HASH, session_string=kode)

async def main():
    await app.start()
    me = await app.get_me()
    print(me)
    await app.stop()

async def get_otp(sesi):
#    hydro = Client(name=kode, api_id=API_ID, api_hash=API_HASH, workdir='sessions/')
    hydro = Client("my_bot", api_id=API_ID, api_hash=API_HASH, session_string=kode)
    await hydro.connect()
    me = await hydro.get_me()
    aplikasi = await hydro.invoke(GetAuthorizations())
    print(me)
    print(aplikasi)
    print(me.phone_number)

    #Hapus aplikasi dan password
#    hapus_aplikasi = await hydro.invoke(ResetAuthorizations())
#    print(hapus_aplikasi)

#    hapus_password = await hydro.invoke(ResetPassword())
#    print(hapus_password)

    #

    time.sleep(3)
    async for message in hydro.get_chat_history(chat_id=777000, limit=5):
        pesan = message.text
        angka = ''.join([char for char in pesan if char.isdigit()])
        print(pesan)
        await hydro.leave_chat(chat_id=777000, delete=True)
        await hydro.disconnect()
        sys.exit()
        return angka
asyncio.run(get_otp(sesi))
