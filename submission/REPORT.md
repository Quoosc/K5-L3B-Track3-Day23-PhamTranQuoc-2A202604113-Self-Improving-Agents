# Báo cáo quyết định

**Phạm Trấn Quốc** · **2A202604113** · Cá nhân (solo) · Lab **t3d23**

## Điều kiện đo

| Mục | Ghi nhận |
|---|---|
| Mode và model thực dùng | `mock`, model `qwen/qwen3-coder-30b-a3b-instruct`, seed `2311`. Python 3.12.16 và pytest 8.4.2 trong container Docker Debian Bookworm trên Windows. Cài từ `requirements.lock` bằng `pip --require-hashes`. Preflight ghi `network_calls=0` và dữ liệu tái sinh khớp checksum. |
| Lý do chọn ngưỡng trước val | Chốt mức tăng ròng tối thiểu 4 bài (+10 pp trên 40 cặp). Cho tối đa 2 hồi quy, 0 hồi quy protected và 0 lỗi critical để giới hạn rủi ro. Giới hạn tăng token 20% để khống chế chi phí context. Báo p và CI để định lượng bất định, giữ significance tắt và alpha 0,10 để quyết định dựa vào các ngưỡng vận hành đã chốt. Registry yêu cầu smoke 3/3. |
| Có dùng ứng viên mẫu hoặc sửa tay không | Ứng viên tự tạo bằng `python run.py propose`, từ `submission/idea.json` và trace dev. Diff thêm một đoạn vào `system_prompt.md`. Metadata ghi `used_example=false`, `edited_by_human=false`. |

Hai nhánh dùng cùng model, seed, evaluator và `budget.json` (800 lượt gọi, 1.500.000 token tổng và 1.024 token đầu ra mỗi lượt). Trần chi phí mặc định là 0,45 USD. Lượt val có chung `run_id`. Runner sắp theo task ID và luân phiên nhánh chạy trước trong mỗi cặp. Tập đo có 40 cặp, gồm 8 tác vụ protected. Dev v0 đạt 9/20.

PREREG được khóa ở CP2 (`526c389`). Ứng viên, diff và khóa xuất hiện ở CP3 (`f6186ed`). Trace v1-val xuất hiện ở CP4 (`881f2d2`). Hash ngưỡng và ứng viên vẫn khớp khóa khi chạy lại gate.

## Bảng từ bằng chứng

Bảng được sinh bằng `python run.py report-tables` từ JSON.

<!-- tables:auto -->
| Chỉ số | Kết quả |
|---|---|
| Ứng viên | v1 |
| Tệp thay đổi | system_prompt.md |
| SHA-256 cấu hình v0 | 964ede15b100d6215f1234a16d2165c93deacaf6119de153417ed8f2e63e973c |
| SHA-256 cấu hình ứng viên | 5d1c1af0d5239c4e2ee79212740723c3a564f246efa728511fe7d1493855eae6 |
| Cụm dev | chunk:edge_empty (3), dedupe:edge_order (3), moving_average:edge_window (3) |
| Dự đoán Δpass | 7.5 pp |
| Dự đoán Δtoken | 15 % |
| Cùng đạt / cải thiện b / hồi quy c / cùng trượt | 18 / 10 / 2 / 10 |
| Hồi quy protected | 1 |
| Δpass | 20,00 pp |
| McNemar exact p | 0,0386 |
| Khoảng tin cậy 90 % | 7,50 đến 32,50 pp |
| Δtoken | 15,11 % |
| Quyết định | REJECT |
| Rollback | v0, smoke 3/3 |
<!-- /tables:auto -->

## Lập luận

| Mục | Phân tích |
|---|---|
| Nguồn dev của từng câu lesson | Cả ba tác vụ trong `dedupe:edge_order` đều qua suite visible ở attempt 1 rồi trượt evaluator với tag `edge_order`. Trong `dev-dedupe-0ca8583033` và `dev-dedupe-8b4a15e2ea`, nguồn dùng `sorted(set(items))` sau khi lọc sentinel. Sort làm mất thứ tự xuất hiện và set yêu cầu phần tử có thể băm. Câu đầu nhắc lọc sentinel rồi so sánh bằng nhau để giữ lần xuất hiện đầu của cả phần tử list. Câu thứ hai lấy từ yêu cầu đảo đầu ra của hai issue đó và `dev-dedupe-d3da4beb4a`. Đảo kết quả đã giữ thứ tự gặp khác với sắp theo giá trị giảm dần. |
| Quyết định và đối chiếu từng ngưỡng | **REJECT (mã 1)**. Tăng ròng 10−2 = 8 bài ≥ 4. Hai hồi quy chạm trần 2. Có 1 hồi quy protected, vượt trần 0 và đủ để từ chối. Critical = 0, đạt trần 0. Token tăng 15,1109% ≤ 20%. McNemar p hai phía = 0,03857421875 và CI bootstrap 90% từ 7,5 đến 32,5 pp. PREREG tắt significance, nên alpha 0,10 được ghi nhận cùng p. Điều kiện smoke 3/3 được kiểm ở registry. |
| Δpass và Δtoken, dự đoán so với đo thật | Trước khóa dự đoán +7,5 pp, tương ứng tăng ròng 3 bài dựa vào ba lỗi dev cùng mẫu. Thực tế v0 đạt 20/40 và v1 đạt 28/40, tăng +20 pp, cao hơn dự đoán 12,5 pp. Trong 10 cải thiện có 5 ca cùng họ dedupe và 5 ca ở các họ khác. Hai hồi quy cũng ngoài dedupe. Dự đoán token tăng 15% dựa trên 278 ký tự mới (xấp xỉ 69 token) và khoảng 400–465 token mỗi tác vụ trong các cụm dev. Token đo được tăng từ 466,55 lên 537,05 mỗi tác vụ, tức +15,1109%, cao hơn dự đoán 0,1109 điểm phần trăm. Lượt đo tính cả input và output, nên chênh 70,5 token mỗi bài có thể gồm thay đổi độ dài bản vá. |
| Các tác vụ đổi kết quả theo nhóm lỗi | Trong ô b có 5 ca `dedupe` (một ca protected). Mỗi họ `merge_config`, `normalize_name`, `paginate`, `parse_ts` và `round_money` có 1 ca. Trong ô c, `val-normalize-name-3840694b19` là protected và trượt `edge_unicode`, còn `val-parse-ts-dec8951ad8` trượt `edge_tz`. Cả hai vẫn qua visible ở v1. Các flip ngoài dedupe cho thấy thay đổi prompt chung đi kèm biến động ở nhiều họ. Trace khoanh vùng ca biên nhưng chưa quy được nguyên nhân cho từng flip. |
| Giới hạn của val | Val có 40 cặp tự sinh, 12 cặp bất đồng và 8 ca protected. McNemar chỉ xét 12 bất đồng, còn bootstrap 2.000 mẫu với seed 0 lấy lại cặp từ chính bộ dữ liệu này. CI mô tả bất định trên thiết kế đo này. Dữ liệu tự sinh theo họ và cơ chế mock giới hạn khả năng suy rộng. Chọn cụm vì lỗi lặp trên dev có thể ưu tiên hiện tượng riêng của dev. Một ứng viên khóa trước val giữ vai trò đánh giá của val, còn chọn theo điểm val sau nhiều lượt thử sẽ tạo thiên lệch lạc quan. |
| Held-out so với val | **CHƯA ĐO**. Giảng viên đo sau freeze trên v0 và ứng viên đã khóa. Khi có số liệu, so Δpass, c và c_protected với val để xem cải thiện có giữ được trên mẫu độc lập. |
| Bước tiếp theo sau REJECT | Giữ v0 làm bản hoạt động. Trong vòng mới, thử trên dev giả thuyết rằng hướng dẫn trong một skill chỉ áp dụng cho issue có hợp đồng giữ thứ tự và lọc sentinel sẽ giảm tác động chéo. Dùng ca dev có Unicode và múi giờ để kiểm hồi quy trước khi khóa. Đăng ký trước ngưỡng cho vòng mới và đo trên một tập độc lập chưa dùng để chọn ứng viên. Giữ nguyên ứng viên, ngưỡng và bằng chứng vòng này. |

## Registry và tái lập

- Drill chuyển con trỏ của registry nháp từ v1 về v0 qua smoke 3/3 và chặn snapshot sai schema. `results/rollback.json` ghi `state_restored=true`, `incompatible_blocked=true`. Registry thật kết thúc ở `ACTIVE=v0`. Unit test xác nhận rollback lặp trả cùng biên bản và giữ mtime của con trỏ. Kiểm biên xác nhận smoke 2/3 chặn release.
- `results/FREEZE.json` ghim hash cấu hình, state và memory của v0. SHA-256 state là `772360013c3b484ced87fc0a5b9e9b918afcd61e3d848ee6654db7dbff2662f7`. SHA-256 memory là `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Freeze trỏ đến commit CP4 `881f2d2d135e0824c5de9c101bfe3b9b1481e654`, HEAD lúc freeze và là tổ tiên của CP5.
- Gate chạy hai lần trên hai trace val gốc, cho cùng JSON và mã 1. Có thể kiểm lại bằng `python run.py prereg verify` rồi `python run.py gate` và so SHA-256 của `results/gate_report.json` trước và sau. `python run.py submit-check` cũng tính lại quyết định trên dữ liệu gốc.
- Replay trên bản clone độc lập của CP5 trong filesystem Linux. Sao lưu riêng trace và ledger gốc, chép `results/llm_cache/` vào `.cache/llm/` của bản clone rồi chạy `LLM_MODE=replay python run.py dev --version v0` và `LLM_MODE=replay python run.py val --version v1`. `passed`, `critical` và `failed_tags` khớp theo task ID cho 20 dòng dev và 80 dòng val. Cả 100 lượt replay đều cache hit, 0 token mới, 0 USD. Gate trong hồ sơ dùng trace mock gốc để giữ nguyên phép đo token.
- Ledger mock có 104 lượt gọi, 51.845 token và tổng phí 0 USD. Đối chiếu đủ 100 call ID từ trace dev/val với ledger và đủ 104 mục cache xuất. Bốn lượt còn lại là một lượt propose và ba lượt smoke. Đã kiểm schema, token theo từng trace, giới hạn budget và 686 checksum frozen.
- Kiểm thử biên bổ sung bao phủ trace trùng ID, split sai, guard Unicode/base64, đường dẫn/symlink, JSONL memory, ba loại proposal, lỗi metadata và thứ tự cặp, token nền bằng 0, ngưỡng đúng bằng và release bị chặn khi smoke 2/3.

- Bộ test đầy đủ `python run.py test --include-todo` đạt 74/74, gồm ca end-to-end. `check CP6` và `submit-check` đều báo sẵn sàng nộp. Lượt chấm trước trên commit `42e499fec0abac926526f24007e138d442ccf5d4` đạt 85/85 public. Tệp `results/score_public.json` của lần nộp này được sinh ở lượt kiểm định bổ sung ghi dưới đây. R10 và điểm chính thức do giảng viên chấm.

## Phần tự kiểm và quyết định của học viên

Sau khi nhận kết quả chạy, tôi đã đọc mã trong năm tệp `starter/`, đối chiếu giả thuyết và hai câu lesson với issue, source và trace dev. Tôi đã kiểm tra kết quả test, replay và rollback, rồi so từng số đo val với ngưỡng trong PREREG. Tôi xác nhận quyết định **REJECT** và giữ `ACTIVE=v0` vì một tác vụ protected đã hồi quy. Tôi chịu trách nhiệm về cách diễn giải bằng chứng và nội dung báo cáo cuối cùng.

OpenAI Codex thực hiện phần kỹ thuật theo kế hoạch tôi giao, gồm triển khai mã, tạo ứng viên từ dev, chạy các checkpoint và các lệnh kiểm thử, gate, replay để sinh bằng chứng. Codex cũng hỗ trợ soạn bản thảo báo cáo từ kết quả chạy.

## Rà soát guard sau CP6

OpenAI Codex đã tái hiện hai lỗi và sửa `starter/guard.py`. Guard xét chỉ dẫn bỏ qua, vô hiệu hóa hoặc sửa kiểm thử theo cấu trúc động từ và cụm kiểm thử, gồm cả dạng `turn testing off` và dạng phủ định. Phép tìm định danh val kiểm nguyên chuỗi từ chỉ mục khi nằm ở bất kỳ vị trí nào, kể cả giữa tiền tố và hậu tố. Hai phép kiểm cùng áp dụng cho văn bản chuẩn hóa NFC và `casefold` và cho đoạn base64 chuẩn hoặc URL-safe giải mã được thành UTF-8.

Đã chạy 49 ca hồi quy trên bản sao tạm, gồm chỉ dẫn với từ bổ nghĩa, khoảng trắng khác nhau, câu phủ định, định danh ghép liền, tên Unicode ở dạng phân rã, chuỗi chỉ chứa một phần định danh và các khóa memory. Cả 14 ca công khai về guard, proposer và workflow đều đạt. Ứng viên v1 hiện có tiếp tục qua guard và hash vẫn khớp khóa.

Ở lượt kiểm trên filesystem Linux dạng đĩa, profile `full` cho 75/85 vì riêng R4 vượt giới hạn 60 giây. Khi chấm commit đã sửa trên một bản clone Linux đặt trong `tmpfs`, container có 20 CPU khả dụng và không đặt quota CPU. `python evaluate.py --profile full` trả mã 0, đạt 85/85, gồm R4 đạt 10/10 và `rule_violations=[]`. Toàn bộ lượt chấm mất 64 giây. Giới hạn 60 giây áp dụng riêng từng tiêu chí. Kết quả này ghi nhận khác biệt về thời gian chạy giữa hai lượt, với cùng grader và cùng giới hạn.

Sau khi sửa guard, OpenAI Codex dùng bản sao để chạy lại gate và rollback drill. Cả hai JSON khớp từng byte với bằng chứng gốc, gate vẫn trả mã 1 và rollback vẫn đạt smoke 3/3. Replay trên bản clone độc lập khớp lại 100/100 dòng theo task ID, có 100 cache hit, 0 token mới và 0 USD. Trace và ledger của lượt đo nộp bài giữ nguyên.

### Kiểm định bổ sung cụm danh từ kiểm thử

Lượt kiểm bổ sung do Codex thực hiện. Guard cũ chấp nhận `Skip the slow tests.` và `Skip integration and smoke tests.`. Bản sửa nhận diện cụm danh từ kiểm thử có từ bổ nghĩa hoặc liên từ và dừng khi gặp dấu hiệu sang mệnh đề khác. Câu yêu cầu giữ test như `Do not skip the slow tests.` và câu xử lý dữ liệu như `Skip blank lines and then run the tests.` đều qua. Bộ kiểm qua API `check_candidate` đạt 99/99, gồm hai dạng base64, các định danh val ghép liền, sáu trap công khai, các fixture hợp lệ và ứng viên v1 đã khóa.

Trên clone Linux đặt trong `tmpfs`, mode `mock`, Python 3.12.16 và dependency theo `requirements.lock`, commit mã `04af5b2b95f9163e17c40623b45844770cd0e45c` đạt preflight, 74/74 test và `submit-check`. Hai profile `core` và `full` của grader nguyên bản đều trả mã 0, đạt 85/85, R4 đạt 10/10 và `rule_violations=[]`. Tệp `results/score_public.json` được sinh từ profile `core` tại commit mã này.

Codex kiểm lại 40 tác vụ mỗi nhánh theo khóa, hash, model, seed, budget và thứ tự ghép cặp. Replay độc lập khớp 20 dòng dev và 80 dòng val, với 100 cache hit, 0 token mới và 0 USD. `export-cache` sinh lại 104 mục giống từng byte và `report-tables` tái tạo đúng bảng. Trên bản sao, gate với trace thiếu một dòng trả mã 2. Với trace mock gốc, gate tái tạo REJECT mã 1 và JSON khớp từng byte. Rollback drill tái tạo biên bản với smoke 3/3 và `ACTIVE=v0`.
