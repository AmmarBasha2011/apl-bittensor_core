"""مولّد تلقائياً — مكتبة bittensor_core لـ APL.

مكتبة bittensor_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bittensor_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITTENSOR_CORE_FUNCS = {
    "بيتينسور_كور_بيتينسور_كور_بو_جبو_ديفيسيس": "bittensor_core.bittensor_core.pow_gpu_devices",
    "بيتينسور_كور_بيتينسور_كور_بو_مين_كبو": "bittensor_core.bittensor_core.pow_mine_cpu",
    "بيتينسور_كور_بيتينسور_كور_جلب_باسورد_فروم_ينفيرونمينت": "bittensor_core.bittensor_core.get_password_from_environment",
    "بيتينسور_كور_بيتينسور_كور_جلب_سيجناتور_فور_راوند": "bittensor_core.bittensor_core.get_signature_for_round",
    "بيتينسور_كور_بيتينسور_كور_جلب_لاتيست_راوند": "bittensor_core.bittensor_core.get_latest_round",
    "بيتينسور_كور_بيتينسور_كور_جلب_ينكريبتيد_كوميت_ف_2": "bittensor_core.bittensor_core.get_encrypted_commit_v2",
    "بيتينسور_كور_بيتينسور_كور_جلب_ينكريبتيد_كوميتمينت": "bittensor_core.bittensor_core.get_encrypted_commitment",
    "بيتينسور_كور_بيتينسور_كور_جينيرات_يكسترينسيك_بروف": "bittensor_core.bittensor_core.generate_extrinsic_proof",
    "بيتينسور_كور_بيتينسور_كور_ديسيرياليز_كيبير_فروم_كيفيل_بيانات": "bittensor_core.bittensor_core.deserialize_keypair_from_keyfile_data",
    "بيتينسور_كور_بيتينسور_كور_ديكريبت": "bittensor_core.bittensor_core.decrypt",
    "بيتينسور_كور_بيتينسور_كور_ديكريبت_كيفيل_بيانات": "bittensor_core.bittensor_core.decrypt_keyfile_data",
    "بيتينسور_كور_بيتينسور_كور_ديكريبت_ويث_سيجناتور": "bittensor_core.bittensor_core.decrypt_with_signature",
    "بيتينسور_كور_بيتينسور_كور_ديكود_ملدسا_ريسيفينج_ادريس": "bittensor_core.bittensor_core.decode_mldsa_receiving_address",
    "بيتينسور_كور_بيتينسور_كور_ديكود_هاشيد_ريسيفينج_ادريس": "bittensor_core.bittensor_core.decode_hashed_receiving_address",
    "بيتينسور_كور_بيتينسور_كور_س_58_ديكود": "bittensor_core.bittensor_core.ss58_decode",
    "بيتينسور_كور_بيتينسور_كور_س_58_ينكود": "bittensor_core.bittensor_core.ss58_encode",
    "بيتينسور_كور_بيتينسور_كور_ساف_باسورد_إلى_ينفيرونمينت": "bittensor_core.bittensor_core.save_password_to_environment",
    "بيتينسور_كور_بيتينسور_كور_ساف_مولتيسيج_اكاونت_يد": "bittensor_core.bittensor_core.safe_multisig_account_id",
    "بيتينسور_كور_بيتينسور_كور_سيرياليزيد_كيبير_إلى_كيفيل_بيانات": "bittensor_core.bittensor_core.serialized_keypair_to_keyfile_data",
    "بيتينسور_كور_بيتينسور_كور_فيريفي": "bittensor_core.bittensor_core.verify",
    "بيتينسور_كور_بيتينسور_كور_فيريفي_صارم": "bittensor_core.bittensor_core.verify_strict",
    "بيتينسور_كور_بيتينسور_كور_فيريفي_ملدسا_اوثوريزاتيون": "bittensor_core.bittensor_core.verify_mldsa_authorization",
    "بيتينسور_كور_بيتينسور_كور_فيريفي_هاشيد_اوثوريزاتيون": "bittensor_core.bittensor_core.verify_hashed_authorization",
    "بيتينسور_كور_بيتينسور_كور_كيفيل_بيانات_هل_ينكريبتيد": "bittensor_core.bittensor_core.keyfile_data_is_encrypted",
    "بيتينسور_كور_بيتينسور_كور_كيفيل_بيانات_هل_ينكريبتيد_انسيبل": "bittensor_core.bittensor_core.keyfile_data_is_encrypted_ansible",
    "بيتينسور_كور_بيتينسور_كور_كيفيل_بيانات_هل_ينكريبتيد_ليجاسي": "bittensor_core.bittensor_core.keyfile_data_is_encrypted_legacy",
    "بيتينسور_كور_بيتينسور_كور_كيفيل_بيانات_هل_ينكريبتيد_ناكل": "bittensor_core.bittensor_core.keyfile_data_is_encrypted_nacl",
    "بيتينسور_كور_بيتينسور_كور_كيفيل_بيانات_ينكريبتيون_ميثود": "bittensor_core.bittensor_core.keyfile_data_encryption_method",
    "بيتينسور_كور_بيتينسور_كور_ملكيم_كدف_يد": "bittensor_core.bittensor_core.mlkem_kdf_id",
    "بيتينسور_كور_بيتينسور_كور_مولتيسيج_اكاونت_يد": "bittensor_core.bittensor_core.multisig_account_id",
    "بيتينسور_كور_بيتينسور_كور_ميتاداتا_ديجيست": "bittensor_core.bittensor_core.metadata_digest",
    "بيتينسور_كور_بيتينسور_كور_يرا_بيرث": "bittensor_core.bittensor_core.era_birth",
    "بيتينسور_كور_بيتينسور_كور_يكدسا_اكاونت_يد": "bittensor_core.bittensor_core.ecdsa_account_id",
    "بيتينسور_كور_بيتينسور_كور_يكدسا_س_58_ينكود": "bittensor_core.bittensor_core.ecdsa_ss58_encode",
    "بيتينسور_كور_بيتينسور_كور_ينكريبت": "bittensor_core.bittensor_core.encrypt",
    "بيتينسور_كور_بيتينسور_كور_ينكريبت_عند_راوند": "bittensor_core.bittensor_core.encrypt_at_round",
    "بيتينسور_كور_بيتينسور_كور_ينكريبت_كيفيل_بيانات": "bittensor_core.bittensor_core.encrypt_keyfile_data",
    "بيتينسور_كور_بيتينسور_كور_ينكريبت_ملكيم_768": "bittensor_core.bittensor_core.encrypt_mlkem768",
    "بيتينسور_كور_بيتينسور_كور_ينكود_باسورد_فور_ينفيرونمينت": "bittensor_core.bittensor_core.encode_password_for_environment",
    "بيتينسور_كور_بيتينسور_كور_ينكود_ملدسا_ريسيفينج_ادريس": "bittensor_core.bittensor_core.encode_mldsa_receiving_address",
    "بيتينسور_كور_بيتينسور_كور_ينكود_هاشيد_ريسيفينج_ادريس": "bittensor_core.bittensor_core.encode_hashed_receiving_address",
    "بيتينسور_كور_بيتينسور_كور_ينير_سيفيرتيكست": "bittensor_core.bittensor_core.inner_ciphertext",
    "بيتينسور_كور_كيفيل_خطأ": "bittensor_core.KeyfileError",
    "بيتينسور_كور_ليدجير_خطأ": "bittensor_core.LedgerError",
    "بيتينسور_كور_ليدجير_ديفيك": "bittensor_core.LedgerDevice",
    "بيتينسور_كور_ليدجير_ديفيك_اب_فيرسيون": "bittensor_core.LedgerDevice.app_version",
    "بيتينسور_كور_ليدجير_ديفيك_ادريس": "bittensor_core.LedgerDevice.address",
    "بيتينسور_كور_ليدجير_ديفيك_سيجن": "bittensor_core.LedgerDevice.sign",
    "بيتينسور_كور_ورونج_باسورد_خطأ": "bittensor_core.WrongPasswordError",
}

BITTENSOR_CORE_CONSTS = {
    "بيتينسور_كور_ECDSA_بوبليك_KEY_LEN": "bittensor_core.ECDSA_PUBLIC_KEY_LEN",
    "بيتينسور_كور_ECDSA_سيجناتور_LEN": "bittensor_core.ECDSA_SIGNATURE_LEN",
    "بيتينسور_كور_بيتينسور_كور_ECDSA_بوبليك_KEY_LEN": "bittensor_core.bittensor_core.ECDSA_PUBLIC_KEY_LEN",
    "بيتينسور_كور_بيتينسور_كور_ECDSA_سيجناتور_LEN": "bittensor_core.bittensor_core.ECDSA_SIGNATURE_LEN",
    "بيتينسور_كور_بيتينسور_كور_سر2519_سيجناتور_LEN": "bittensor_core.bittensor_core.SR25519_SIGNATURE_LEN",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_ECDSA": "bittensor_core.bittensor_core.CRYPTO_ECDSA",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_سر2519": "bittensor_core.bittensor_core.CRYPTO_SR25519",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_فالكون1024": "bittensor_core.bittensor_core.CRYPTO_FALCON1024",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_فالكون1024_هاشيد": "bittensor_core.bittensor_core.CRYPTO_FALCON1024_HASHED",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_فالكون512": "bittensor_core.bittensor_core.CRYPTO_FALCON512",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_فالكون512_هاشيد": "bittensor_core.bittensor_core.CRYPTO_FALCON512_HASHED",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_ملدسا65": "bittensor_core.bittensor_core.CRYPTO_MLDSA65",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_ملدسا65_FIXED": "bittensor_core.bittensor_core.CRYPTO_MLDSA65_FIXED",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_هاشيد": "bittensor_core.bittensor_core.CRYPTO_HASHED",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_هاشيد_يد2519": "bittensor_core.bittensor_core.CRYPTO_HASHED_ED25519",
    "بيتينسور_كور_بيتينسور_كور_كريبتو_يد2519": "bittensor_core.bittensor_core.CRYPTO_ED25519",
    "بيتينسور_كور_بيتينسور_كور_يد2519_سيجناتور_LEN": "bittensor_core.bittensor_core.ED25519_SIGNATURE_LEN",
    "بيتينسور_كور_سر2519_سيجناتور_LEN": "bittensor_core.SR25519_SIGNATURE_LEN",
    "بيتينسور_كور_كريبتو_ECDSA": "bittensor_core.CRYPTO_ECDSA",
    "بيتينسور_كور_كريبتو_سر2519": "bittensor_core.CRYPTO_SR25519",
    "بيتينسور_كور_كريبتو_فالكون1024": "bittensor_core.CRYPTO_FALCON1024",
    "بيتينسور_كور_كريبتو_فالكون1024_هاشيد": "bittensor_core.CRYPTO_FALCON1024_HASHED",
    "بيتينسور_كور_كريبتو_فالكون512": "bittensor_core.CRYPTO_FALCON512",
    "بيتينسور_كور_كريبتو_فالكون512_هاشيد": "bittensor_core.CRYPTO_FALCON512_HASHED",
    "بيتينسور_كور_كريبتو_ملدسا65": "bittensor_core.CRYPTO_MLDSA65",
    "بيتينسور_كور_كريبتو_ملدسا65_FIXED": "bittensor_core.CRYPTO_MLDSA65_FIXED",
    "بيتينسور_كور_كريبتو_هاشيد": "bittensor_core.CRYPTO_HASHED",
    "بيتينسور_كور_كريبتو_هاشيد_يد2519": "bittensor_core.CRYPTO_HASHED_ED25519",
    "بيتينسور_كور_كريبتو_يد2519": "bittensor_core.CRYPTO_ED25519",
    "بيتينسور_كور_يد2519_سيجناتور_LEN": "bittensor_core.ED25519_SIGNATURE_LEN",
}

IMPORT_MODULES = ['bittensor_core', 'bittensor_core.bittensor_core']
IMPORT_CHECK = r"(?<![\w.])(?:bittensor_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITTENSOR_CORE_HELP = [
    "# bittensor_core - مكتبة bittensor_core للغة APL",
]

_BITTENSOR_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bittensor_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITTENSOR_CORE_CONSTS:
        return BITTENSOR_CORE_CONSTS[word]
    if word in BITTENSOR_CORE_FUNCS:
        return BITTENSOR_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITTENSOR_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITTENSOR_CORE_TOKEN.sub(_bittensor_core_replace, text)
