# -*- coding: utf-8 -*-
import requests
import json
import time
from urllib.parse import urlparse, parse_qs

import pymongo

import sys, io
# 防止终端编码问题导致的 UnicodeEncodeError（忽略无法编码的字符）
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='ignore')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='ignore')

# 硬编码的游戏URL（直接写死）。请将其设置为包含 ot/otk、gi、l 等参数的完整游戏地址。
DEFAULT_GAME_URL = "https://m.pgsoft-games.com/65/index.html?ot=ca7094186b309ee149c55c8822e7ecf2&l=zh&btt=2&f=%2F%2Fpublic.pgsoft-games.com%2Fweb-lobby%2Fclose%2F%3Foperator_token%3Dca7094186b309ee149c55c8822e7ecf2%26language%3Dzh%23tgWebAppData%3Dquery_id%253DAAFCOrVHAwAAAEI6tUdx_D-7%2526user%253D%25257B%252522id%252522%25253A7645510210%25252C%252522first_name%252522%25253A%252522%2525E6%25259C%2525AC%2525E6%25259C%2525AC%252522%25252C%252522last_name%252522%25253A%252522%252522%25252C%252522username%252522%25253A%252522jnd28bb%252522%25252C%252522language_code%252522%25253A%252522zh-hans%252522%25252C%252522is_premium%252522%25253Atrue%25252C%252522allows_write_to_pm%252522%25253Atrue%25252C%252522photo_url%252522%25253A%252522https%25253A%25255C%25252F%25255C%25252Ft.me%25255C%25252Fi%25255C%25252Fuserpic%25255C%25252F320%25255C%25252F8iuitoYGfZEWt3inzEcwl6lZKlzlz_FkgKGjaMknKrQkbrqA3fnrR6E5nMp-7QoF.svg%252522%25257D%2526auth_date%253D1748966509%2526signature%253DKIMDOg5VLFmp1NPJu3YWI7toiRnAsL-B9HkYB8Ttg-BSXdL6xe_CdWd2w0FVdb60kg-sydgccH4et2P4KxuzAg%2526hash%253Df45e18ed2897f7e5df5d9a98f73ff7f76655edcbd72ecca8d99ab7573ce4c1e9%26tgWebAppVersion%3D8.0%26tgWebAppPlatform%3Dweb%26tgWebAppThemeParams%3D%257B%2522bg_color%2522%253A%2522%2523ffffff%2522%252C%2522button_color%2522%253A%2522%25233390ec%2522%252C%2522button_text_color%2522%253A%2522%2523ffffff%2522%252C%2522hint_color%2522%253A%2522%2523707579%2522%252C%2522link_color%2522%253A%2522%252300488f%2522%252C%2522secondary_bg_color%2522%253A%2522%2523f4f4f5%2522%252C%2522text_color%2522%253A%2522%2523000000%2522%252C%2522header_bg_color%2522%253A%2522%2523ffffff%2522%252C%2522accent_text_color%2522%253A%2522%25233390ec%2522%252C%2522section_bg_color%2522%253A%2522%2523ffffff%2522%252C%2522section_header_text_color%2522%253A%2522%25233390ec%2522%252C%2522subtitle_text_color%2522%253A%2522%2523707579%2522%252C%2522destructive_text_color%2522%253A%2522%2523df3f40%2522%257D%23mobile%23games%26&rurl=%2F%2Fpublic.pgsoft-games.com%2Fweb-lobby%2Fclose%2F%3Foperator_token%3Dca7094186b309ee149c55c8822e7ecf2%26languagDzh%23tgWebAppData%3Dquery_id%253DAAFCOrVHAwAAAEI6tUdx_D-7%2526user%253D%25257B%252522id%252522%25253A7645510210%25252C%252522first_name%252522%25253A%252522%2525E6%25259C%2525AC%2525E6%25259C%2525AC%252522%25252C%252522last_name%252522%25253A%252522%252522%25252C%252522username%252522%25253A%252522jnd28bb%252522%25252C%252522language_code%252522%25253A%252522zh-hans%252522%25252C%252522is_premium%252522%25253Atrue%25252C%252522allows_write_to_pm%252522%25253Atrue%25252C%252522photo_url%252522%25253A%252522https%25253A%25255C%25252F%25255C%25252Ft.me%25255C%25252Fi%25255C%25252Fuserpic%25255C%25252F320%25255C%25252F8iuitoYGfZEWt3inzEcwl6lZKlzlz_FkgKGjaMknKrQkbrqA3fnrR6E5nMp-7QoF.svg%252522%25257D%2526auth_date%253D1748966509%2526signature%253DKIMDOg5VLFmp1NPJu3YWI7toiRnAsL-B9HkYB8Ttg-BSXdL6xe_CdWd2w0FVdb60kg-sydgccH4et2P4KxuzAg%2526hash%253Df45e18ed2897f7e5df5d9a98f73ff7f76655edcbd72ecca8d99ab7573ce4c1e9%26tgWebAppVersion%3D8.0%26tgWebAppPlatform%3Dweb%26tgWebAppThemeParams%3D%257B%2522bg_color%2522%253A%2522%2523ffffff%2522%252C%2522button_color%2522%253A%2522%25233390ec%2522%252C%2522button_text_color%2522%253A%2522%2523ffffff%2522%252C%2522hint_color%2522%253A%2522%2523707579%2522%252C%2522link_color%2522%253A%2522%252300488f%2522%252C%2522secondary_bg_color%2522%253A%2522%2523f4f4f5%2522%252C%2522text_color%2522%253A%2522%2523000000%2522%252C%2522header_bg_color%2522%253A%2522%2523ffffff%2522%252C%2522accent_text_color%2522%253A%2522%25233390ec%2522%252C%2522section_bg_color%2522%253A%2522%2523ffffff%2522%252C%2522section_header_text_color%2522%253A%2522%25233390ec%2522%252C%2522subtitle_text_color%2522%253A%2522%2523707579%2522%252C%2522destructive_text_color%2522%253A%2522%2523df3f40%2522%257D%23mobile%23games%26&date=1748968326949&or=02uvcvke%3Driuqhv-icogu%3Deqo&__hv=2fMEQCIEymgXM4IzWChxiy4x60oJDqXJ7vmPoNToZJcXh7KOxZAiB7j4e2ppNfBu1SZN6IQH0YTxfcfxtyDe4ut%2FjFZJAdEg%3D%3D&__sv=010401YytG6oT6vOl81kKt_NDwR6QjynyruQC7y9kpWiV7QEg"  # 例如: "https://m.pgsoft-games.com/65/index.html?otk=XXXX&gi=65&l=zh"
# 成功拿到 GameInfo 后，默认自动请求的 Spin 次数（按 downloads.py 风格解析与打印）

# Mongo 连接与集合选择：与 downloads.py 对齐（db=game_records, collection=game_<gi>）
def connect_mongodb(game_id=None):
    try:
        client = pymongo.MongoClient("mongodb+srv://maomao20220226_db_user:370084ekrqSIQ4se@cluster0.xmdekir.mongodb.net/")
        db = client["game_records"]
        collection_name = f"game_{game_id}" if game_id else "gameid"
        collection = db[collection_name]
        print(f"✅ MongoDB 连接成功，使用集合: {collection_name}")
        return collection
    except Exception as e:
        print(f"❌ MongoDB 连接失败: {e}")
        return None

DEFAULT_SPIN_COUNT = 10
DEFAULT_TIMEOUT_RETRIES = 55



def verify_session(btt=2, vc=2, pf=2, l="zh", gi=65, tk="null", otk="ca7094186b309ee149c55c8822e7ecf2", trace_id="TWZBTN06"):
    """
    验证 PG Soft 游戏会话

    参数:
    - btt: 下注类型 (默认: 2)
    - vc: 版本控制 (默认: 2)
    - pf: 平台 (默认: 2)
    - l: 语言 (默认: "zh")
    - gi: 游戏ID (默认: 65)
    - tk: 令牌 (默认: "null")
    - otk: 操作令牌 (默认: "ca7094186b309ee149c55c8822e7ecf2")
    - trace_id: 追踪ID (默认: "TWZBTN06")
    """

    # 构建URL
    url = "https://api.pgsoft-games.com/web-api/auth/session/v2/verifySession?traceId=" + str(trace_id)

    # 请求头
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/x-www-form-urlencoded',

    }

    # Cookies
    cookies = {
        '_ga_T0ZVL59YJL': 'GS2.1.s1757143437$o1$g0$t1757143437$j60$l0$h0',
        '_ga': 'GA1.1.1799269138.1757143437'
    }

    # 请求数据
    data = {
        'btt': str(btt),
        'vc': str(vc),
        'pf': str(pf),
        'l': l,
        'gi': str(gi),
        'tk': tk,
        'otk': otk
    }

    print(f"🔗 请求URL: {url}")
    print(f"📝 请求数据: {data}")

    try:
        # 发送POST请求
        response = requests.post(
            url=url,
            headers=headers,
            cookies=cookies,
            data=data,
            timeout=30
        )

        print(f"📊 响应状态码: {response.status_code}")

        if response.status_code == 200:
            try:
                response_json = response.json()
                print("✅ 请求成功!")

                # 解析关键字段
                parsed_data = parse_session_response(response_json)
                if parsed_data:
                    print("🔍 解析到的关键信息:")
                    for key, value in parsed_data.items():
                        print(f"   {key}: {value}")

                print(f"📄 完整响应数据: {json.dumps(response_json, ensure_ascii=False, indent=2)}")
                return response_json
            except json.JSONDecodeError:
                print("⚠️  响应不是JSON格式")
                print(f"📄 响应内容: {response.text}")
                return {"raw_response": response.text}
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            return None

    except requests.exceptions.Timeout:
        print("⏰ 请求超时")
        return None
    except requests.exceptions.RequestException as e:
        print(f"❌ 请求失败: {e}")
        return None
    except Exception as e:
        print(f"❌ 执行出错: {e}")
        return None

def interactive_session_verify():
    """交互式会话验证"""
    print("🎮 PG Soft 会话验证工具")
    print("=" * 40)

    # 获取参数
    print("📝 请输入参数 (直接回车使用默认值):")

    btt = input("btt (下注类型, 默认: 2): ").strip()
    btt = int(btt) if btt else 2

    vc = input("vc (版本控制, 默认: 2): ").strip()
    vc = int(vc) if vc else 2

    pf = input("pf (平台, 默认: 2): ").strip()
    pf = int(pf) if pf else 2

    l = input("l (语言, 默认: zh): ").strip()
    l = l if l else "zh"

    gi = input("gi (游戏ID, 默认: 65): ").strip()
    gi = int(gi) if gi else 65

    tk = input("tk (令牌, 默认: null): ").strip()
    tk = tk if tk else "null"

    otk = input("otk (操作令牌): ").strip()
    if not otk:
        otk = "ca7094186b309ee149c55c8822e7ecf2"
        print(f"使用默认otk: {otk}")

    trace_id = input("trace_id (追踪ID, 默认: TWZBTN06): ").strip()
    trace_id = trace_id if trace_id else "TWZBTN06"

    print("\n🚀 开始验证会话...")

    # 执行验证
    result = verify_session(btt, vc, pf, l, gi, tk, otk, trace_id)

    return result

def batch_session_verify(game_ids, otk, other_params=None):
    """批量验证多个游戏ID的会话"""
    if other_params is None:
        other_params = {}

    results = {}

    for gi in game_ids:
        print(f"\n🎮 验证游戏ID: {gi}")

        # 合并参数
        params = {
            'gi': gi,
            'otk': otk,
            **other_params
        }

        result = verify_session(**params)
        results[gi] = result

        # 添加延迟避免请求过快
        time.sleep(1)

    return results


def parse_session_response(response_json):
    """
    从 verifySession 响应中提取关键信息，例如 tk 和 geu。
    返回示例:
    {
        "tk": "349221E3-4C27-405A-B7F1-3072E977F1B7",
        "geu": "game-api/mahjong-ways/",
        "game_api_base": "https://api.pgsoft-games.com/game-api/mahjong-ways/"
    }
    """
    try:
        if not isinstance(response_json, dict):
            return None

        result = {}

        # 常见位置: 顶层或 dt 下
        candidates = [response_json]
        if isinstance(response_json.get("dt"), dict):
            candidates.append(response_json["dt"])

        for c in candidates:
            if not isinstance(c, dict):
                continue
            if "tk" in c and c.get("tk"):
                result["tk"] = c.get("tk")
            if "geu" in c and c.get("geu"):
                result["geu"] = c.get("geu")

        # 递归搜索兜底
        def _search(obj):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if k == "tk" and "tk" not in result and v:
                        result["tk"] = v
                    if k == "geu" and "geu" not in result and v:
                        result["geu"] = v
                    _search(v)
            elif isinstance(obj, list):
                for item in obj:
                    _search(item)

        if "tk" not in result or "geu" not in result:
            _search(response_json)

        # 组装完整的 game api 基础 URL
        if "geu" in result:
            geu_path = str(result["geu"]).lstrip("/")
            result["game_api_base"] = "https://api.pgsoft-games.com/{}".format(geu_path)

        return result if result else None

    except Exception:
        return None




def _find_first_list_value(obj, key):
    """在嵌套 JSON 中查找名为 key 的列表的第一个元素"""
    if isinstance(obj, dict):
        if key in obj and isinstance(obj[key], list) and obj[key]:
            return obj[key][0]
        for v in obj.values():
            val = _find_first_list_value(v, key)
            if val is not None:
                return val
    elif isinstance(obj, list):
        for item in obj:
            val = _find_first_list_value(item, key)
            if val is not None:
                return val
    return None


def extract_cs_ml_first(gameinfo_json):
    """从 GameInfo 响应中提取 cs 与 ml 的首个值"""
    try:
        cs_first = _find_first_list_value(gameinfo_json, "cs")
        ml_first = _find_first_list_value(gameinfo_json, "ml")
        return {"cs_first": cs_first, "ml_first": ml_first}
    except Exception:
        return {"cs_first": None, "ml_first": None}

# ===== 按 downloads.py 风格的 Spin 解析/计算辅助 =====


def calculate_mul(si_data):
    """计算 mul 值：rwsp 所有 value 相加 除以 (tbb / cs / ml)"""
    try:
        required_fields = ["tbb", "cs", "ml", "rwsp"]
        for field in required_fields:
            if field not in si_data:
                print(f"⚠️  未找到 {field} 字段，无法计算 mul")
                return None

        tbb = si_data["tbb"]
        cs = si_data["cs"]
        ml = si_data["ml"]
        rwsp = si_data["rwsp"]

        if not isinstance(rwsp, dict):
            print("⚠️  rwsp 不是字典格式")
            return None
        if cs == 0 or ml == 0:
            print("⚠️  cs 或 ml 为 0，无法除法计算")
            return None

        base_value = tbb / cs / ml
        print(f"🧮 基础值: {tbb} / {cs} / {ml} = {base_value}")
        if base_value == 0:
            print("⚠️  基础值为 0，无法除法计算")
            return None

        rwsp_sum = sum(rwsp.values())
        print(f"🧮 rwsp 总和: {rwsp_sum}")

        initial_mul = rwsp_sum / base_value
        print(f"🧮 初步 mul: {rwsp_sum} / {base_value} = {initial_mul}")

        snww_product = get_snww_product(si_data)
        if snww_product is None:
            snww_product = 1

        wm_value = si_data.get("wm", 1)
        print(f"🧮 wm 值: {wm_value}")

        final_mul = initial_mul * snww_product * wm_value
        final_mul = round(final_mul, 2)
        print(f"✨ 最终 mul: {initial_mul} × {snww_product} × {wm_value} = {final_mul}")
        return final_mul
    except Exception as e:
        print(f"❌ 计算 mul 失败: {e}")
        return None


def get_snww_product(si_data):
    """获取 snww 字段中所有 value 的乘积"""
    try:
        if "snww" not in si_data:
            print("ℹ️  未找到 snww 字段，使用默认值 1")
            return None
        snww = si_data["snww"]
        if not isinstance(snww, dict):
            print("⚠️  snww 不是字典格式，使用默认值 1")
            return None
        if not snww:
            print("ℹ️  snww 字典为空，使用默认值 1")
            return None
        product = 1
        values = list(snww.values())
        print(f"🧮 snww 字典: {snww}")
        for v in values:
            product *= v
        print(f"🎯 snww 乘积: {' × '.join(map(str, values))} = {product}")
        return product
    except Exception as e:
        print(f"❌ 获取 snww 乘积失败: {e}")
        return None

# ===== Spin 请求（模仿 downloads.py 的解析/打印风格） =====

def spin_once(geu, tk, btt=2, pf=2, trace_id="SPINX001", form_data=None, cookies=None, extra_headers=None, collection=None, timeout_retries=DEFAULT_TIMEOUT_RETRIES):
    geu_path = str(geu).strip("/")
    url = f"https://api.pgsoft-games.com/{geu_path}/v2/Spin?traceId={trace_id}"
    headers = {
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.9',
        'content-type': 'application/x-www-form-urlencoded',
        'origin': 'https://m.pgsoft-games.com',
        'referer': 'https://m.pgsoft-games.com/',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
    }
    if isinstance(extra_headers, dict):
        headers.update(extra_headers)
    if cookies is None:
        cookies = {
            '_ga_T0ZVL59YJL': 'GS2.1.s1757143437$o1$g0$t1757143437$j60$l0$h0',
            '_ga': 'GA1.1.1799269138.1757143437'
        }
    data = {
        'btt': str(btt),
        'atk': tk,
        'pf': str(pf)
    }
    if isinstance(form_data, dict):
        # 允许外部补充/覆盖特定字段
        data.update(form_data)

    print(f"🔗 Spin URL: {url}")
    print(f"📝 Spin 表单: {data}")

    for attempt in range(1, int(timeout_retries) + 1):
        try:
            resp = requests.post(url, headers=headers, cookies=cookies, data=data, timeout=30)
            print(f"📊 Spin 状态码: {resp.status_code} (attempt {attempt}/{timeout_retries})")
            if resp.status_code == 200:
                try:
                    j = resp.json()
                    print("✅ Spin 成功!")
                    print_spin_summary_from_json(j)
                    simplified = extract_simplified_data_from_spin_json(j)
                    if simplified is not None:
                        save_spin_data(collection, simplified)
                    return j
                except json.JSONDecodeError:
                    print("⚠️ Spin 响应非 JSON，返回文本")
                    return {"raw_text": resp.text}
            else:
                print(f"❌ Spin 失败: {resp.status_code}")
                print(resp.text)
                return None
        except (requests.exceptions.Timeout, requests.exceptions.ReadTimeout) as e:
            print(f"⏳ Spin 超时，第 {attempt}/{timeout_retries} 次重试...")
            if attempt < int(timeout_retries):
                time.sleep(1.0)
                continue
            print("❌ 超时重试已达上限，放弃该次 Spin")
            return None
        except KeyboardInterrupt:
            print("🛑 用户中断操作")
            raise
        except Exception as e:
            print(f"❌ Spin 出错: {e}")
            return None


def extract_nst(resp_json):
    """尽量从响应中提取 NST（优先级：顶层 -> dt -> si），未找到则返回 None"""
    try:
        if not isinstance(resp_json, dict):
            return None
        for key in ("NST", "nst"):
            if key in resp_json:
                return int(resp_json[key])
        dt = resp_json.get("dt")
        if isinstance(dt, dict):
            for key in ("NST", "nst"):
                if key in dt:
                    return int(dt[key])
            si = dt.get("si")
            if isinstance(si, dict):
                for key in ("NST", "nst"):
                    if key in si:
                        return int(si[key])
        return None
    except Exception:
        return None




def spin_loop(geu, tk, count=DEFAULT_SPIN_COUNT, delay_sec=0.5, btt=2, pf=2, form_data=None, collection=None):
    """
    外层 for 执行 count 次；内层 while 在每次外层迭代中，若解析到 NST 且 != 1，则继续 Spin，直到 NST == 1 才退出内层循环。
    支持用户中断（Ctrl+C）：立即停止内层与外层循环。
    """
    results = []
    for i in range(int(count or 0)):
        print(f"\n==== 第 {i+1}/{count} 次 Spin 组 ====")
        inner = 1
        while True:
            trace = f"SPIN{i+1:02d}" if inner == 1 else f"SPIN{i+1:02d}-{inner:02d}"
            try:
                r = spin_once(geu=geu, tk=tk, btt=btt, pf=pf, trace_id=trace, form_data=form_data, collection=collection)
            except KeyboardInterrupt:
                print("🛑 用户中断操作")
                return results
            results.append(r)
            if not isinstance(r, dict):
                print("⚠️ 本次响应非 JSON 或请求失败，结束本组内层循环")
                break
            nst = extract_nst(r)
            if nst is not None:
                print(f"   🧭 NST: {nst}")
            else:
                print("⚠️ 未解析到 NST，结束本组内层循环以避免死循环")
                break
            if nst == 1:
                break
            inner += 1
            time.sleep(max(0.0, float(delay_sec)))
        if i < count - 1:
            time.sleep(max(0.0, float(delay_sec)))
    return results



def print_spin_summary_from_json(resp_json):
    """按 downloads.py 的风格打印 dt/si 关键信息，并计算 mul"""
    try:
        if not isinstance(resp_json, dict):
            return
        dt = resp_json.get("dt")
        if not isinstance(dt, dict):
            return
        si = dt.get("si")
        if not isinstance(si, dict):
            return

        spin_info = {}
        for k_src, k_dst in [
            ("aw", "award"), ("tb", "total_bet"), ("tbb", "total_bet_before"),
            ("tw", "total_win"), ("wp", "win_positions"), ("rl", "reel_layout"),
            ("rwsp", "reel_win_positions"), ("fs", "free_spins"), ("ml", "multiplier"),
            ("cs", "coin_size"), ("fb", "feature_buy")
        ]:
            if k_src in si:
                spin_info[k_dst] = si[k_src]


        print("🎲 解析Spin数据:")
        print(f"   💰 总下注: {spin_info.get('total_bet', 'N/A')}")
        print(f"   🏆 总赢取: {spin_info.get('total_win', 'N/A')}")
        print(f"   🎯 奖励: {spin_info.get('award', 'N/A')}")
        if spin_info.get('free_spins'):
            print(f"   🎰 免费旋转: {spin_info['free_spins']}")
        if spin_info.get('multiplier'):
            print(f"   ✨ 倍数: {spin_info['multiplier']}")

        mul_val = calculate_mul(si)
        if mul_val is not None:
            print(f"   🔢 mul: {mul_val}")
    except Exception as e:
        print(f"❌ 打印 Spin 摘要失败: {e}")

# ===== 从 Spin 响应构建简化数据并保存到 Mongo（对齐 downloads.py 逻辑） =====

def extract_simplified_data_from_spin_json(resp_json):
    try:
        if not isinstance(resp_json, dict):
            return None
        dt = resp_json.get("dt")
        if not isinstance(dt, dict):
            return None
        si = dt.get("si")
        if not isinstance(si, dict):
            return None
        simplified = {"si": si}
        if "sid" in si:
            simplified["_id"] = si["sid"]
        if "psid" in si:
            simplified["psid"] = si["psid"]
        elif "psid" in dt:
            simplified["psid"] = dt["psid"]
        mul_value = calculate_mul(si)
        if mul_value is not None:
            simplified["mul"] = mul_value
        return simplified
    except Exception as e:
        print(f"❌ 提取简化数据失败: {e}")
        return None


def save_spin_data(collection, simplified_data):
    try:
        if collection is None or not isinstance(simplified_data, dict):
            return
        sid = simplified_data.get("_id")
        psid = simplified_data.get("psid")
        si_data = simplified_data.get("si")
        current_mul = simplified_data.get("mul", 0)

        print(f"🔍 检查数据关系:\n   🆔 sid: {sid}\n   🔗 psid: {psid}\n   ✨ current_mul: {current_mul}")

        if sid is not None and psid is not None and sid != psid:
            print(f"📝 sid != psid，查找 _id = {psid} 的文档...")
            existing_doc = collection.find_one({"_id": psid})
            if existing_doc:
                print(f"✅ 找到目标文档，将 si 数据添加到数组中")
                update_operations = {}
                if "si" in existing_doc:
                    if isinstance(existing_doc["si"], list):
                        update_operations["$push"] = {"si": si_data}
                    else:
                        original_si = existing_doc["si"]
                        update_operations["$set"] = {"si": [original_si, si_data]}
                else:
                    update_operations["$set"] = {"si": [si_data]}
                if current_mul is not None and current_mul != 0:
                    existing_mul = existing_doc.get("mul", 0)
                    new_mul = existing_mul + current_mul
                    update_operations.setdefault("$set", {})["mul"] = new_mul
                    print(f"✨ mul 累加: {existing_mul} + {current_mul} = {new_mul}")
                collection.update_one({"_id": psid}, update_operations)
                print(f"🔄 数据已更新到文档 _id: {psid}")
            else:
                print(f"❌ 未找到 _id = {psid} 的文档，创建新文档")
                new_doc = {"_id": sid, "si": [si_data]}
                if psid:
                    new_doc["psid"] = psid
                if current_mul is not None:
                    new_doc["mul"] = current_mul
                result = collection.insert_one(new_doc)
                print(f"✅ 新文档已创建，ID: {result.inserted_id}")
        else:
            print(f"📄 创建新的独立文档")
            new_doc = {"si": [si_data]}
            if sid is not None:
                new_doc["_id"] = sid
            if psid:
                new_doc["psid"] = psid
            if current_mul is not None:
                new_doc["mul"] = current_mul
            try:
                result = collection.insert_one(new_doc)
                print(f"✅ 新文档已创建，ID: {getattr(result, 'inserted_id', None)}")
            except Exception as insert_error:
                if "duplicate key" in str(insert_error):
                    print(f"⚠️  文档已存在，尝试更新...")
                    update_ops = {"$push": {"si": si_data}}
                    if current_mul is not None:
                        update_ops["$inc"] = {"mul": current_mul}
                    collection.update_one({"_id": sid}, update_ops)
                    print(f"✅ 数据已更新到现有文档")
                else:
                    raise insert_error
    except Exception as e:
        print(f"❌ 保存数据失败: {e}")
        try:
            result = collection.insert_one(simplified_data)
            print(f"✅ 回退保存成功，ID: {getattr(result, 'inserted_id', None)}")
        except:
            print(f"❌ 回退保存也失败")




def game_info_get(geu, tk, btt=2, pf=2, trace_id="OGXHLV06", cookies=None, extra_headers=None):
    """
    调用 GameInfo/Get 接口。
    注意：这里按服务端习惯把 verifySession 返回的 tk 替换为此处的 atk 发送。
    示例等价 curl:
      curl 'https://api.pgsoft-games.com/game-api/mahjong-ways/v2/GameInfo/Get?traceId=OGXHLV06' \
        -H 'content-type: application/x-www-form-urlencoded' \
        --data-raw 'btt=2&atk=<tk>&pf=2'
    """
    try:
        geu_path = str(geu).strip("/")
        url = f"https://api.pgsoft-games.com/{geu_path}/v2/GameInfo/Get?traceId={trace_id}"

        headers = {
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://m.pgsoft-games.com',
            'referer': 'https://m.pgsoft-games.com/',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
        }
        if isinstance(extra_headers, dict):
            headers.update(extra_headers)

        if cookies is None:
            cookies = {
                '_ga_T0ZVL59YJL': 'GS2.1.s1757143437$o1$g0$t1757143437$j60$l0$h0',
                '_ga': 'GA1.1.1799269138.1757143437'
            }

        data = {
            'btt': str(btt),
            'atk': tk,   # 关键：这里使用 verifySession 的 tk 作为 atk 发送
            'pf': str(pf)
        }

        print(f"🔗 GameInfo URL: {url}")
        print(f"📝 表单数据: {data}")

        resp = requests.post(url, headers=headers, cookies=cookies, data=data, timeout=30)
        print(f"📊 GameInfo 状态码: {resp.status_code}")

        if resp.status_code == 200:
            try:
                j = resp.json()
                print("✅ GameInfo 成功!")
                vals = extract_cs_ml_first(j)
                print(f"cs 首个: {vals.get('cs_first')}, ml 首个: {vals.get('ml_first')}")
                return j
            except json.JSONDecodeError:
                print("⚠️ GameInfo 响应非 JSON，返回文本")
                return {"raw_text": resp.text}
        else:
            print(f"❌ GameInfo 失败: {resp.status_code}")
            print(resp.text)
            return None

    except Exception as e:
        print(f"❌ GameInfo 出错: {e}")
        return None


def verify_and_get_game_info(otk, gi=65, l="zh", btt=2, pf=2, trace_id_verify="TWZBTN06", trace_id_gameinfo="OGXHLV06", spin_count=DEFAULT_SPIN_COUNT, spin_delay_sec=1.5):
    """
    先 verifySession，解析出 tk 与 geu，然后请求 GameInfo/Get（将 tk 作为 atk）。
    若 GameInfo 成功，则按 downloads.py 风格继续 for 循环请求 Spin 并打印摘要。
    """
    v = verify_session(btt=btt, vc=2, pf=pf, l=l, gi=gi, tk="null", otk=otk, trace_id=trace_id_verify)
    if not v:
        print("❌ verifySession 失败，无法继续 GameInfo/Get")
        return None

    parsed = parse_session_response(v) or {}
    tk_val = parsed.get('tk')
    geu_val = parsed.get('geu')

    if not tk_val or not geu_val:
        print("❌ 未从 verifySession 响应中解析到 tk 或 geu")
        return None

    print(f"🔁 使用 tk → atk: {tk_val}")
    print(f"🔗 使用 geu 路径: {geu_val}")

    gi_res = game_info_get(geu=geu_val, tk=tk_val, btt=btt, pf=pf, trace_id=trace_id_gameinfo)

    # GameInfo 成功后，继续进行 Spin 循环（不保存文件，仅打印）
    if gi_res is not None and (spin_count or 0) > 0:
        print(f"\n▶️ GameInfo 成功，开始进行 {spin_count} 次 Spin...")
        # 从 GameInfo 提取 cs/ml 的首个值，作为 Spin 表单参数，并补充 sn/id/ss/wk
        base_form = {"sn": "1", "id": "0", "ss": "[]", "wk": "0_C"}
        try:
            vals = extract_cs_ml_first(gi_res) or {}
            csf = vals.get("cs_first")
            mlf = vals.get("ml_first")
            if csf is not None:
                base_form["cs"] = str(csf)
            if mlf is not None:
                base_form["ml"] = str(mlf)
            print(f"🧩 Spin 将携带: {base_form}")
        except Exception:
            print("⚠️ 提取 cs/ml 失败，继续仅携带默认 sn/id/ss/wk")
        collection = connect_mongodb(gi)
        spin_loop(geu=geu_val, tk=tk_val, count=spin_count, delay_sec=spin_delay_sec, btt=btt, pf=pf, form_data=base_form, collection=collection)

    return gi_res



def start_from_game_url(game_url, btt=2, pf=2, default_gi=65, default_l="zh", trace_id_verify="TWZBTN06", trace_id_gameinfo="OGXHLV06", spin_count=DEFAULT_SPIN_COUNT, spin_delay_sec=0.5):
    """
    从游戏 URL 自动解析参数 (ot/otk、gi、l)，然后串行执行：
    verifySession → 解析 tk/geu → GameInfo/Get → for 循环 Spin（按 downloads.py 风格打印）。
    返回 GameInfo/Get 的结果。
    """
    try:
        parsed = urlparse(game_url)
        qs = parse_qs(parsed.query)

        # 兼容多种参数命名
        otk = (qs.get('otk') or qs.get('ot') or qs.get('operator_token') or [None])[0]
        l = (qs.get('l') or qs.get('lang') or [default_l])[0]
        gi_str = (qs.get('gi') or qs.get('game_id') or qs.get('gameid') or [str(default_gi)])[0]
        try:
            gi = int(gi_str)
        except Exception:
            gi = default_gi

        if not otk:
            print("❌ URL 中未找到 ot/otk/operator_token 参数")
            return None

        print(f"🔎 解析 URL 成功: otk={otk}, gi={gi}, l={l}")
        return verify_and_get_game_info(
            otk=otk, gi=gi, l=l, btt=btt, pf=pf,
            trace_id_verify=trace_id_verify,
            trace_id_gameinfo=trace_id_gameinfo,
            spin_count=spin_count,
            spin_delay_sec=spin_delay_sec
        )
    except Exception as e:
        print(f"❌ 解析 URL 失败: {e}")
        return None



def main():
    """默认直接执行：从硬编码的游戏URL自动开始（相当于原菜单的选项 4）。"""
    print("🎮 PG Soft 会话验证工具")
    print("=" * 50)
    game_url = (DEFAULT_GAME_URL or "").strip()
    print(f"使用硬编码的游戏URL: {game_url or '(未设置)'}")
    if not game_url:
        print("请先在 pgsoft_session.py 顶部设置 DEFAULT_GAME_URL 为你的游戏URL")
        return
    print("开始从URL解析并继续...")
    start_from_game_url(game_url)
    # 直接结束，不进入交互式菜单

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 用户中断操作")
    except Exception as e:
        print(f"\n❌ 程序出错: {e}")
