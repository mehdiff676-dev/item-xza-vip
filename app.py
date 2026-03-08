#━━━━━━━━━━━━━━━━━━━
#𝗠𝗬 𝗨𝗦𝗘𝗥 : @xza_antiban
#━━━━━━━━━━━━━━━━━━━
import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import requests
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
from flask import Flask, request, jsonify
from typing import List

#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
app = Flask(__name__)
app.title = "FreeFire Items API"
app.description = "API لإرسال العناصر إلى FreeFire"

freefire_version = "OB52"

#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    30,
    0,
    '',
    'data.proto'
)
_sym_db = _symbol_database.Default()
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\ndata.proto\"7\n\x12InnerNestedMessage\x12\x0f\n\x07\x66ield_6\x18\x06 \x01(\x03\x12\x10\n\x08\x66ield_14\x18\x0e \x01(\x03\"\x87\x01\n\nNestedItem\x12\x0f\n\x07\x66ield_1\x18\x01 \x01(\x05\x12\x0f\n\x07\x66ield_2\x18\x02 \x01(\x05\x12\x0f\n\x07\x66ield_3\x18\x03 \x01(\x05\x12\x0f\n\x07\x66ield_4\x18\x04 \x01(\x05\x12\x0f\n\x07\x66ield_5\x18\x05 \x01(\x05\x12$\n\x07\x66ield_6\x18\x06 \x01(\x0b\x32\x13.InnerNestedMessage\"@\n\x0fNestedContainer\x12\x0f\n\x07\x66ield_1\x18\x01 \x01(\x05\x12\x1c\n\x07\x66ield_2\x18\x02 \x03(\x0b\x32\x0b.NestedItem\"A\n\x0bMainMessage\x12\x0f\n\x07\x66ield_1\x18\x01 \x01(\x05\x12!\n\x07\x66ield_2\x18\x02 \x03(\x0b\x32\x10.NestedContainerb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'data_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_INNERNESTEDMESSAGE']._serialized_start=14
  _globals['_INNERNESTEDMESSAGE']._serialized_end=69
  _globals['_NESTEDITEM']._serialized_start=72
  _globals['_NESTEDITEM']._serialized_end=207
  _globals['_NESTEDCONTAINER']._serialized_start=209
  _globals['_NESTEDCONTAINER']._serialized_end=273
  _globals['_MAINMESSAGE']._serialized_start=275
  _globals['_MAINMESSAGE']._serialized_end=340

key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
iv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])

# قائمة الأيتام الثابتة
FIXED_ITEMS = [
    90200028, 90200029, 90200030, 90200031, 90200032,
    90200033, 90200034, 90200035, 90200036, 90200037,
    90200038, 90200039, 90200040, 90200041, 90200042
]

def prepare_items_data(items_list):
    """
    تحضير بيانات العناصر بتنسيق البروتوبوف
    """
    data = MainMessage()
    data.field_1 = 1
    container1 = data.field_2.add()
    container1.field_1 = 1
    
    items_config = [
        {"field_1": 2, "field_4": 1, "field_6": {"field_6": items_list[0]}},
        {"field_1": 2, "field_4": 1, "field_5": 4, "field_6": {"field_6": items_list[1]}},
        {"field_1": 2, "field_4": 1, "field_5": 2, "field_6": {"field_6": items_list[2]}},
        {"field_1": 13, "field_3": 1, "field_6": {"field_6": items_list[3]}},
        {"field_1": 13, "field_3": 1, "field_4": 2, "field_6": {"field_6": items_list[4]}},
        {"field_1": 13, "field_3": 1, "field_5": 2, "field_6": {"field_6": items_list[5]}},
        {"field_1": 13, "field_3": 1, "field_5": 4, "field_6": {"field_6": items_list[6]}},
        {"field_1": 13, "field_3": 1, "field_4": 2, "field_5": 2, "field_6": {"field_6": items_list[7]}},
        {"field_1": 13, "field_3": 1, "field_4": 2, "field_5": 4, "field_6": {"field_6": items_list[8]}},
        {"field_1": 13, "field_3": 1, "field_4": 4, "field_6": {"field_6": items_list[9]}},
        {"field_1": 13, "field_3": 1, "field_4": 4, "field_5": 2, "field_6": {"field_6": items_list[10]}},
        {"field_1": 13, "field_3": 1, "field_4": 4, "field_5": 4, "field_6": {"field_6": items_list[11]}},
        {"field_1": 13, "field_3": 1, "field_4": 6, "field_6": {"field_6": items_list[12]}},
        {"field_1": 13, "field_3": 1, "field_4": 6, "field_5": 2, "field_6": {"field_6": items_list[13]}},
        {"field_1": 13, "field_3": 1, "field_4": 6, "field_5": 4, "field_6": {"field_6": items_list[14]}}
    ]
    
    for item_config in items_config:
        item = container1.field_2.add()
        item.field_1 = item_config["field_1"]
        if "field_3" in item_config:
            item.field_3 = item_config["field_3"]
        if "field_4" in item_config:
            item.field_4 = item_config["field_4"]
        if "field_5" in item_config:
            item.field_5 = item_config["field_5"]
        item.field_6.field_6 = item_config["field_6"]["field_6"]
    
    container2 = data.field_2.add()
    container2.field_1 = 9
    item7 = container2.field_2.add()
    item7.field_4 = 3
    item7.field_6.field_14 = 3048205855
    item8 = container2.field_2.add()
    item8.field_4 = 3
    item8.field_5 = 3
    item8.field_6.field_14 = 3048205855
    
    return data

def encrypt_and_send(jwt_token, items_list):
    """
    تشفير البيانات وإرسالها إلى سيرفر FreeFire
    """
    # تحضير البيانات
    data = prepare_items_data(items_list)
    data_bytes = data.SerializeToString()
    
    # تشفير البيانات
    padded_data = pad(data_bytes, AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted_data = cipher.encrypt(padded_data)
    
    # تجهيز الهيدرز
    url = "https://clientbp.ggblueshark.com/SetPlayerGalleryShowInfo"
    headers = {
        "Expect": "100-continue",
        "Authorization": f"Bearer {jwt_token}",
        "X-Unity-Version": "2018.4.11f1",
        "X-GA": "v1 1",
        "ReleaseVersion": freefire_version,
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 11; SM-A305F Build/RP1A.200720.012)",
        "Host": "clientbp.ggblueshark.com",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip"
    }
    
    # إرسال الطلب
    response = requests.post(url, headers=headers, data=encrypted_data, timeout=30)
    return response

@app.route("/send", methods=["GET"])
def send_items():
    """
    إرسال العناصر الثابتة إلى حساب FreeFire باستخدام JWT فقط
    """
    
    jwt_token = request.args.get('jwt')
    
    if not jwt_token:
        return jsonify({
            "status": "error", 
            "message": "يجب إدخال JWT token"
        }), 400
    
    print(f"🔑 JWT المستخدم: {jwt_token[:50]}...")
    print(f"🎯 العناصر الثابتة: {FIXED_ITEMS}")
    
    try:
        print("🚀 تحضير البيانات وإرسالها إلى FreeFire...")
        response = encrypt_and_send(jwt_token, FIXED_ITEMS)
        
        print(f"📡 استجابة FreeFire: {response.status_code}")
        print(f"📦 محتوى الاستجابة: {response.text[:200]}...")
        
        if response.status_code == 200:
            return jsonify({
                "status": "success",                
                "message": "تم إرسال العناصر بنجاح",
                "items_sent": FIXED_ITEMS,
                "status_code": response.status_code,
                "response": response.text
            })
        else:
            return jsonify({
                "status": "error",
                "message": "فشل في إرسال العناصر",
                "items_attempted": FIXED_ITEMS,
                "status_code": response.status_code,
                "response": response.text
            }), response.status_code
            
    except requests.exceptions.Timeout:
        return jsonify({
            "status": "error", 
            "message": "انتهت مهلة الاتصال بسيرفر FreeFire"
        }), 504
    except requests.exceptions.RequestException as e:
        return jsonify({
            "status": "error", 
            "message": f"خطأ في الشبكة: {str(e)}"
        }), 500
    except Exception as e:
        print(f"❌ خطأ غير متوقع: {str(e)}")
        return jsonify({
            "status": "error", 
            "message": f"خطأ غير متوقع: {str(e)}"
        }), 500

@app.route("/", methods=["GET"])
def root():
    return jsonify({
        "message": "مرحباً بك في FreeFire Items API", 
        "usage": "استخدم /send?jwt=YOUR_JWT_TOKEN",
        "items_sent": FIXED_ITEMS,
        "example": "http://127.0.0.1:8000/send?jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "note": "يتم إرسال 15 عنصر محدد مسبقاً تلقائياً"
    })

if __name__ == "__main__":
    print("🚀 تشغيل FreeFire Items API...")
    print(f"🌐 العنوان: http://127.0.0.1:8000")
    print(f"📦 العناصر الثابتة: {FIXED_ITEMS}")
    print("🔑 المستخدم يدخل JWT فقط")
    app.run(host="0.0.0.0", port=8000, debug=True)