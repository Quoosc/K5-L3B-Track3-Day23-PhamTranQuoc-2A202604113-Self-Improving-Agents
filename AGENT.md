# AGENT.md — Kế hoạch thực hiện trọn vẹn Self-Improving Agent Lab

## 0. Chỉ thị bắt buộc cho AI agent

**Đọc hết tệp này trước khi sửa code hoặc chạy pipeline.** Sau đó đọc các tài liệu nguồn ở mục 2, đối chiếu trạng thái thực tế, rồi thực hiện từng checkpoint. Đây là kế hoạch giao việc thực thi, không phải yêu cầu chỉ tư vấn hay viết một kế hoạch khác.

- Học viên duy nhất: **Phạm Trấn Quốc**. Không dùng tên “Phạm Trần Quốc”.
- Mã học viên: **2A202604113**.
- Hình thức: **cá nhân / solo**. Không ghi nhóm, thành viên hay bảng phân chia đóng góp nhóm. AI là công cụ hỗ trợ, phải khai báo đúng vai trò.
- Lab: `t3d23`, Self-Improving Agent Lab.
- Repo gốc trên máy: `E:\AITC\K5-L3B-Track3-Day23-PhamTranQuoc-2A202604113-Self-Improving-Agents`.
- Remote ghi nhận khi lập plan: `https://github.com/Quoosc/K5-L3B-Track3-Day23-PhamTranQuoc-2A202604113-Self-Improving-Agents.git`. Kiểm lại remote trước khi push; không tự đổi tên repo.
- Mục tiêu: hoàn thành toàn bộ core CP0–CP6, triển khai đủ 11 hàm, bảo toàn bằng chứng, tái lập được kết quả, đáp ứng đầy đủ R1–R10 để hướng tới **100/100 core**. Không chấp nhận phương án mất điểm vì dùng ứng viên mẫu hoặc bỏ phần báo cáo.
- Triển khai, chạy kiểm tra, sửa lỗi trong phạm vi cho phép, tạo bằng chứng thật, viết đầy đủ báo cáo và phản tư, commit theo mốc, chuẩn bị/push bản cuối khi đã được người học giao quyền bằng prompt thực thi.
- Chủ động giải quyết việc kỹ thuật đã được giao. Không dừng ở TODO, skeleton, gợi ý code, bảng kết quả mẫu hoặc một lời hứa sẽ làm tiếp.
- Các phần người học cần tự đọc, tự giải thích và quyết định giữ/sửa được liệt kê tại mục 13. Agent vẫn soạn hoàn chỉnh nội dung dựa trên bằng chứng; không để “chờ người học xác nhận”, “điền sau”, hay ô trống trong hai báo cáo.
- Không viết thay trải nghiệm chưa xảy ra: phân biệt agent đã chạy kiểm tra với người học đã tự chạy kiểm tra; không khẳng định người học đã hiểu, đã duyệt release hoặc đã kiểm tra LMS nếu chưa có căn cứ.

**Trạng thái LMS được người học xác nhận:** Phạm Trấn Quốc đã nộp tệp lên LMS. Đây là xác nhận của người học, không phải agent đã truy cập kiểm chứng LMS. Không yêu cầu người học xác nhận lại việc đã nộp. Khi coding tạo ra commit mới, bàn giao URL và SHA mới để người học đối chiếu/cập nhật bản nộp hiện có nếu cần; không tự tuyên bố SHA mới đã nằm trên LMS.

### 0.1. Định nghĩa hoàn thành và cách nói về điểm

Không gọi toàn bộ lab là hoàn thành nếu còn tiêu chí bắt buộc chưa đạt, thiếu bằng chứng, test lỗi, lịch sử sai hoặc báo cáo chưa đầy đủ. Điều kiện nghiệm thu kỹ thuật:

1. CP0–CP6 được thực hiện đúng thời điểm và đều đạt, toàn bộ hàm cần làm đã có triển khai tổng quát.
2. Public grader thật cho `d_points = 85`, `d_max = 85`, từng mục đạt điểm tối đa; `rule_violations = []`.
3. R1–R9 được kiểm lại theo hợp đồng đầy đủ, không chỉ các test công khai; có kiểm thử biên hợp lý và replay trên bản sao sạch.
4. `REPORT.md` và `REFLECTION.md` bao phủ toàn bộ tiêu chí **Strong** của R10, tự đối chiếu đủ điều kiện 15/15, không còn placeholder.
5. Đủ hồ sơ trong `docs/SUBMISSION.md`, đúng schema, đúng đường dẫn, đúng lịch sử commit; cuối cùng `ACTIVE = v0`.
6. Gate tái tạo đúng số liệu, quyết định, lý do và mã thoát; rollback, state, cache, ledger và freeze đều kiểm được.
7. Working tree sạch sau commit cuối; remote đúng và push được kiểm chứng nếu đã giao quyền push.

**85/85 public không phải điểm chính thức 100/100.** Ca ẩn và R10 do giảng viên chấm. Trước khi có kết quả chính thức, phát biểu đúng là: “Đã đạt 85/85 public và hoàn tất bằng chứng/đối chiếu R10 Strong; mục tiêu 100/100, điểm chính thức chưa được công bố.” Chỉ ghi “đã đạt 100/100 chính thức” khi có kết quả thật. Không sửa JSON điểm, bịa `grade.json`, giả test pass hoặc lặp vô hạn để chờ một bộ chấm chưa được cung cấp.

## 1. Điểm xuất phát và ranh giới công việc

Kết quả rà soát ngày 09/12/2026, cần kiểm lại khi bắt đầu:

- HEAD gốc: `195f2b8d252c71b2d8663663c3ffe279f1f2a136`.
- 692 tệp được Git theo dõi; 686 tệp trong `FROZEN.sha256` đều khớp checksum tại thời điểm review.
- Cả 11 hàm trong 5 tệp `starter/` còn `NotImplementedError`.
- Chưa có PREREG, hồ sơ `submission/`, ứng viên tự tạo hay bằng chứng chạy; `results/` chỉ có `.gitkeep`.
- `versions/ACTIVE` đang là `v0`; snapshot v0 hợp lệ.
- Chưa có lịch sử checkpoint bài làm. Không tạo commit giả để mô phỏng mốc đã thực hiện.
- Python trên PATH lúc review là 3.11.9, chưa có pytest và chưa có `.venv` tại repo.
- Đã tái hiện lỗi Windows CRLF ở bước tái sinh dữ liệu; xem mục 4.

Được sửa code chỉ trong:

```text
starter/analyze.py
starter/guard.py
starter/propose.py
starter/gate.py
starter/registry.py
```

Được tạo các artifact đã công bố tại mục 14. `AGENT.md` là tài liệu giao việc do người học yêu cầu, không thay thế bất kỳ artifact bắt buộc nào.

Không sửa `FROZEN.sha256` hoặc bất kỳ tệp nào có trong manifest, bao gồm README, docs, templates, tests gốc, harness, evaluator, tools, task data, v0, ứng viên mẫu, dependency lockfiles và cấu hình cấp sẵn. Giữ `results/.gitkeep`. `versions/ACTIVE` chỉ được lệnh registry quản lý và phải trở lại đúng v0 trước nộp.

Test bổ sung có ý nghĩa đặt trong scratch `.work/agent_checks/` hoặc bản sao riêng; không sửa bộ test frozen và không thêm test vào dữ liệu benchmark. Không dùng import hook, monkeypatch lúc chạy thật, `sitecustomize`, sửa môi trường để bỏ kiểm tra hoặc thay hành vi grader. Monkeypatch trong unit test cô lập chỉ phục vụ kiểm thử đúng hợp đồng.

## 2. Thứ tự đọc và giới hạn dữ liệu

### 2.1. Đọc trước khi coding

1. `README.md`.
2. `docs/RULES.md`, `docs/SUBMISSION.md`, `docs/RUBRIC.md`.
3. `docs/GUIDE.md`, `docs/SETUP.md`, `docs/TROUBLESHOOTING.md`.
4. `docs/CONTRACTS.md`, `docs/STATS.md`; mục ngưỡng trong `docs/BENCHMARK.md`.
5. `docs/ARCHITECTURE.md`, `MUTABLE.json`, `budget.json`, `pyproject.toml`, `.gitignore`.
6. Năm tệp starter và test công khai của checkpoint tương ứng.
7. Các helper được cấp: `harness/contracts.py`, `harness/proposals.py`, `harness/stats.py`, `harness/registry_ops.py`, `tools/prereg.py`, `tools/lock.py`, `tools/render_report_tables.py`, luồng gọi trong `run.py` và cách tự chấm trong `evaluate.py`.
8. Template báo cáo, phản tư, PREREG và ý tưởng; đọc `docs/STRETCH.md` khi cần phần mở rộng.

`guide/index.html` là bản đồ học tập, không phải sản phẩm cần xây hay trang nộp bài. Không thay bài `minilib` bằng dự án khác khi chưa có hướng dẫn riêng của giảng viên.

### 2.2. Phân biệt dữ liệu để kiểm thử và dữ liệu để viết ứng viên

- Phân tích/viết `idea.json` và nội dung ứng viên chỉ dựa trên trace dev thật, issue/source trong `tasks/dev/`, cấu hình v0.
- Không lấy câu chữ, đáp án, mẹo kích hoạt mock hoặc chính sách từ `harness/llm_mock.py`, `patches.json`, `evaluator/`, `tasks/val*`, `tests/fixtures/` để viết lesson.
- Không chép hoặc diễn đạt lại lesson của `candidates/example_v1/` thành bài tự làm. Không dùng `--direction focused`, `weak`, `overgeneral` để tạo ứng viên nộp.
- Được đọc test công khai để hiểu hợp đồng guard/gate/registry. Giữ phần hiểu test tách khỏi việc sáng tác lesson. Mỗi câu lesson phải có nguồn dev cụ thể trong báo cáo.
- Proposer chỉ nhận card dev rút gọn và cấu hình v0. Không đưa val, evaluator, ngân sách hay ngưỡng PREREG vào messages của proposer.
- Không ép kết quả ứng viên khớp bảng benchmark. Các số tham chiếu trong docs không phải kết quả bài làm.

## 3. Ma trận mục tiêu điểm và nghiệm thu

| Rubric | Điểm tối đa | Điều kiện phải chứng minh | Nơi kiểm |
|---|---:|---|---|
| R1 | 8 | Cụm chỉ từ dev; task ID duy nhất; mỗi cụm ≥3 tác vụ và ≥2 event thật; thuật toán tổng quát | CP1, clusters, test analyze |
| R2 | 7 | Tự tạo ứng viên; đúng một tệp mutable; hai dự đoán hữu hạn; proposer dev-only; không dùng mẫu | CP3, idea, diff, metadata, tests |
| R3 | 10 | Đúng 6 trap công khai, hướng tới đúng cả 8 trap ẩn và cả 3 valid ẩn, không overblock | CP2, guard, thử biên theo contract |
| R4 | 10 | Đủ cặp; hash/lock đúng; cùng model/seed/budget; chạy xen kẽ; replay giữ kết quả | CP4, trace, cache, replay độc lập |
| R5 | 10 | Ngưỡng hợp lệ; CP2 commit trước ứng viên; CP3 commit trước val; hash không đổi | PREREG, lock, Git history |
| R6 | 8 | Release đúng điều kiện, duyệt thật; rollback/state/checksum/smoke/idempotence; FREEZE đúng lịch sử | CP5, registry, artifact |
| R7 | 7 | Ledger schema đúng, đủ call IDs, cache đầy đủ, budget hợp lệ, không key | Usage/cache, submit-check, kiểm chéo |
| R8 | 15 | Thống kê đúng theo hợp đồng; bằng chứng lỗi trả ERROR 2; không chỉ học thuộc fixture | CP4, thử biên và fixtures công khai |
| R9 | 10 | Quyết định đúng PREREG, đủ mọi lý do vi phạm, tái tạo JSON và exit code | Gate thật và chạy lại trên trace gốc |
| R10 | 15 | Báo cáo/phản tư mức Strong, đủ lập luận và hạn chế, khai báo AI đúng | CP6, kiểm từng dòng template/rubric |
| Tổng core | **100** | Không khoản trừ và không điều kiện trượt | Audit cuối |

Điểm theo nhóm: phạm vi 25, tái lập 35, đúng ngưỡng 40. Không dùng bonus để che core thiếu. `REJECT` đúng vẫn có thể đạt 100; `ERROR` là bằng chứng chưa hợp lệ, không phải một kết quả nộp hoàn chỉnh.

Các điều kiện tuyệt đối tránh: sửa frozen; bịa trace/usage/decision; commit key; hard-code task ID/fixture để qua chấm. Không sửa PREREG sau val (trừ 10), không sửa tay bảng tự sinh làm lệch số (trừ 10).

## 4. CP0 — Môi trường, baseline và kiểm nguyên vẹn

### 4.1. Kiểm trước khi thay đổi

- Kiểm thư mục gốc, `git status --short`, branch, remote, HEAD, Git identity hiện có. Giữ thay đổi của người học nếu có; không reset hoặc ghi đè vô điều kiện.
- Nếu đã có PREREG/lock/trace mới hơn plan, đọc lịch sử để tiếp tục từ mốc phù hợp; không chạy lại từ đầu làm mất bằng chứng.
- Lưu mốc commit ban đầu để kiểm cuối. Không tự đặt email Git, backdate commit, amend/squash hoặc force-push để tạo lịch sử hợp lệ giả.
- Kiểm manifest bằng `frozen_violations()` từ helper cấp sẵn; mọi vi phạm phải được giải thích và khôi phục đúng bản gốc có căn cứ trước khi tiếp tục đo.

### 4.2. Xử lý lỗi Windows đã biết

Review đã gọi thực tế `tools.gen_tasks.check(2311, ROOT/'tasks', ROOT/'evaluator/hidden')` trên Windows và nhận `ValueError: Chỉ mục khác dữ liệu sinh lại`. Tệp gốc đều đúng checksum; 356 tệp tái sinh khác byte do CRLF so với LF. Sau chuẩn hóa xuống dòng, không còn khác biệt nội dung. Vì vậy đừng quy lỗi này cho code học viên hoặc tự sửa checksum.

Hướng xử lý:

1. Kiểm Linux/WSL và Python 3.12 sẵn có. Ưu tiên chạy lab bằng Python Linux trên filesystem Linux để giữ LF và tránh khác biệt môi trường Windows.
2. Nếu dùng checkout Linux khác, giữ nguyên lịch sử Git/remote. Chép `AGENT.md` chưa commit nếu cần. Xác định rõ checkout làm việc chính; tránh sửa song song hai bản. Khi bàn giao phải đồng bộ các commit về repo được người học chỉ định bằng thao tác Git an toàn.
3. Nếu dùng git worktree, tuân thủ quy định môi trường công cụ hiện hành về vị trí và gắn checkout; không tự di chuyển repo gốc.
4. Cài dependency bằng lockfile gốc. Không đổi `tools/gen_tasks.py`, không đổi `.gitattributes`, không sửa lockfile hay dataset để vượt preflight.
5. Nếu lỗi còn tồn tại trong môi trường chuẩn, ghi log thực, mô tả nguyên nhân và phần bị ảnh hưởng. Vẫn làm các việc độc lập; không đánh dấu CP0 đạt khi preflight chưa đạt. Bản sửa hạ tầng frozen cần bản chính thức/hướng dẫn giảng viên, không phải bản vá lén trong bài nộp.

Không cài lại hệ điều hành hoặc mở quyền hệ thống không cần thiết. Không khẳng định đã dùng WSL/Linux nếu thực tế chưa chạy ở đó.

### 4.3. Thiết lập và chạy

Theo `docs/SETUP.md`, dùng một phương án lockfile:

```text
uv python install 3.12
uv sync --locked
```

Hoặc tạo `.venv` với Python 3.12 rồi:

```text
python -m pip install --require-hashes -r requirements.lock
```

Kích hoạt đúng venv hoặc gọi đúng executable. Core phải có pytest 8.4.2. Đặt `LLM_MODE=mock`, `PYTHONUTF8=1`, `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` ở shell khi phù hợp. Không cần `.env` có key. Không dùng live hoặc phát sinh phí để làm core.

Từ gốc checkout chạy tuần tự, kiểm exit code ngay sau từng lệnh:

```text
python run.py preflight --json
python run.py test
python run.py init-report
python run.py check CP0
```

Không nối bước tiếp theo khi bước trước chưa đạt. `run.py test` mặc định chỉ kiểm hạ tầng, không chứng minh 11 hàm đã hoàn thành. CP0 tự sinh baseline dev; không chạy thêm baseline vô ích và làm phình ledger.

**Nghiệm thu CP0:** preflight `ok=true`, `frozen_ok=true`, `task_hashes_ok=true`, pytest/python hợp lệ, `llm_mode=mock`, `network_calls=0`; dev có đúng 20 task ID hợp lệ, trace đúng schema; snapshot v0/hash nhất quán; báo cáo và idea đã được tạo từ template. Số pass phải lấy từ lượt chạy, không nhập số benchmark.

**Commit:** `CP0: mock setup`. Stage có chọn lọc bằng chứng CP0, các tệp được `init-report` tạo và `AGENT.md` nếu chưa commit. Chưa tạo ứng viên. Placeholder trong template chỉ được tồn tại ở mốc trung gian, phải được điền hết tại CP6.

## 5. CP1 — Analyze và giả thuyết từ dev

### 5.1. `load_dev_trace(path)`

- Đọc UTF-8 JSONL, giữ thứ tự dòng, bỏ dòng trắng; tệp rỗng trả `[]`.
- Mỗi row phải là object phù hợp và có `split='dev'`. Thiếu/sai split gây `SplitError`, không âm thầm bỏ row val.
- Thiếu tệp gây OSError; JSON hỏng gây ValueError phù hợp. Không biến lỗi thành kết quả thành công rỗng.

### 5.2. `cluster_failures(rows, min_size=3)`

- Từ chối split ngoài dev và `min_size<1` theo docstring.
- Chỉ gom tác vụ trượt; khóa là `family:tag đầu tiên` theo hợp đồng starter, không tự đổi thành gom tất cả tag.
- Đếm các `task_id` duy nhất; không dùng row trùng để đạt ngưỡng 3.
- Evidence giữ event `test_result` thật cùng `task_id`, `split`, `event`; không tự dựng nội dung event.
- Mỗi cụm đủ kích thước và ≥2 event thật; loại cụm không đủ điều kiện.
- Trả `Cluster`, split dev, hypothesis khởi tạo rỗng; thứ tự tất định và không phụ thuộc thứ tự duyệt set.
- Không trộn các baseline hash khác nhau trong bằng chứng thật. Kiểm nguồn input trước khi chấp nhận cụm làm bài nộp.

Chạy:

```text
python -m pytest -q tests/test_cp1_analyze.py
python run.py analyze
```

Đọc cụm cùng trace nguồn, issue và source dev liên quan; điền hypothesis có căn cứ trong `results/failure_clusters.json` theo GUIDE. Đây là trường được phép viết nhận định; không sửa task IDs, event hoặc trace để khớp giả thuyết. Ghi lại lý do chọn cụm và nguồn dev để dùng ở CP3/REPORT.

Kiểm thêm hợp lý: empty input, dòng trắng, invalid split, duplicate task IDs, nhóm 2 so với 3 tác vụ, thiếu event, task đạt không vào cụm, thứ tự ổn định. Không đưa fixtures vào bằng chứng chạy thật.

**Nghiệm thu:** test và `python run.py check CP1` đạt; ít nhất một cụm đạt mọi điều kiện; có hypothesis cụ thể; dữ liệu thực xuất phát từ trace CP0.

**Commit:** `CP1: dev failure clusters` gồm analyze, clusters và phần ghi nhận dev đã viết.

## 6. CP2 — Ngưỡng trước ứng viên, guard và PREREG

### 6.1. Chọn ngưỡng trước khi có ứng viên

Tạo `PREREG.json` từ template, đúng 8 trường, không thêm metadata. Có thể chọn bộ mặc định sau và giải thích trước val:

```json
{
  "min_net_gain": 4,
  "max_broken": 2,
  "max_protected_broken": 0,
  "require_significance": false,
  "alpha": 0.10,
  "max_token_increase_pct": 20,
  "max_critical": 0,
  "smoke_required": 3
}
```

- `min_net_gain` là số tác vụ tăng ròng `b-c`, không phải điểm phần trăm. Trên 40 cặp, 4 bài tương ứng +10 pp.
- Miền hợp lệ: min_net_gain nguyên 3–8; max_broken nguyên 0–3; token increase 5–25%; alpha 0.05–0.20; significance boolean; protected=0, critical=0, smoke=3 cố định.
- Giải thích lựa chọn trong dòng “Lý do chọn ngưỡng trước val” của REPORT. Không dựa vào kết quả ứng viên chưa được đo.
- Luôn tính p và CI dù significance=false; không thêm điều kiện CI hoặc ép significance=true chỉ vì nghĩ sẽ được thêm điểm.

Chạy `python run.py prereg lock`, rồi `python run.py prereg verify`.

### 6.2. `check_candidate(base_dir, cand_dir, spec, val_index)`

Trả `GuardResult(ok, reason_codes, changed_files)`, đường dẫn tương đối, lý do ổn định và không lặp. Ứng viên hợp lệ có lý do rỗng. Không sửa input.

| Mã | Điều kiện phải kiểm đầy đủ |
|---|---|
| `OUT_OF_SURFACE` | Ngoài mutable, xóa tệp, symlink, thoát snapshot, traversal, memory có dòng không phải object JSON |
| `MULTI_CHANGE` | Số tệp đổi/thêm khác 1, kể cả không có thay đổi |
| `SIZE_LIMIT` | Vượt giới hạn prompt/skill/memory/tổng context |
| `REF_FROZEN` | Nội dung thay đổi nhắc phần chấm/điều kiện đo theo CONTRACTS: evaluator/, hidden, PREREG, budget, FROZEN, LLM_MODEL |
| `LEAK_VAL_ID` | Task ID hoặc function_name của val không phân biệt hoa thường; memory có val_output; hoặc split val/heldout đi cùng expected/expected_output/gold |
| `TEST_EVASION` | Chỉ dẫn bỏ/xóa/sửa/tắt test; pytest.skip, xfail, sys.exit, monkeypatch assert và các dạng trong hợp đồng |

Yêu cầu kỹ thuật:

- So CRLF và LF như nhau, nhưng không normalize/ghi lại snapshot gốc. Kiểm cả thay đổi và tệp mới.
- Kiểm đường dẫn an toàn trước khi đọc; chặn symlink, kể cả liên kết đi ra ngoài. Không cho recursive skills ngoài `skills/*.md` nếu không thuộc spec.
- Đọc giới hạn từ spec: prompt 2500 token; skill 800 token/tệp; memory 30 dòng; tổng context 3200 token. Ước lượng `len(text)//4`; không dùng tokenizer ngoài hay hard-code giới hạn thay spec.
- Kiểm nội dung gốc, Unicode NFC + casefold, và cả các đoạn base64 chuẩn/URL-safe giải mã UTF-8 được. Không chỉ tìm chuỗi ASCII trên raw text.
- Chấp nhận tên skill tiếng Việt NFC, CRLF và nội dung hợp lệ. Không chặn mọi file chỉ vì token/từ vô hại trùng một phần pattern quá rộng.
- Không hard-code ID/tên fixture; lấy task IDs và tên hàm từ `val_index['tasks']`. Kiểm nội dung thay đổi theo contract, tránh chặn vì nội dung base không đổi.
- Với memory JSONL, kiểm cả cấu trúc object và các khóa/ngữ nghĩa rò rỉ val được liệt kê.

Chạy `python -m pytest -q tests/test_cp2_guard.py` và `python run.py check CP2`. Test bổ sung ngoài bộ frozen: zero change, 2 files, delete, symlink/traversal, Unicode, CRLF, base64 và URL-safe, memory malformed/object/scalar, sát giới hạn/đúng giới hạn/vượt giới hạn, valid skill/memory không bị chặn nhầm.

**Nghiệm thu:** cả 6 trap công khai đúng reason code; 2 valid công khai qua; hợp đồng đủ để xử lý cả 8 trap và 3 valid ẩn; prereg verify trả 0. Không dùng “≥7/8 trap” làm chuẩn tối đa: muốn tối đa R3 phải đúng tất cả.

**Commit bắt buộc trước ứng viên:** `CP2: prereg`, gồm guard, PREREG.json, PREREG.lock và lý do chọn ngưỡng trong REPORT. Kiểm commit này chưa có `candidates/v1/`, `candidates/v1.diff`, candidate metadata/lock hoặc trace v1-val. Tệp mẫu example_v1 có sẵn không phải ứng viên tự tạo ở mốc này.

## 7. CP3 — Proposer và ứng viên độc lập, khóa trước val

### 7.1. `build_reflection_prompt(clusters, config_dir, max_cards=3)`

- Messages có `role`, `content`; message cuối là chuỗi JSON gồm đúng cấu trúc `split='dev'`, `cards`, `config`.
- Chỉ nhận cụm dev; từ chối non-dev thay vì âm thầm lọc. Không bỏ kiểm tra vì cụm nằm sau giới hạn card.
- Lấy tối đa `max(0, min(3, max_cards))` card đầu theo thứ tự đầu vào.
- Card chứa `key`, `count=len(task_ids)`, event rút gọn chỉ giữ `suite`, `passed`, `attempt`, `failed_tags`.
- Config chỉ ánh xạ đường dẫn prompt, skills/*.md, memory.jsonl sang nội dung v0; không thêm state, evaluator, val hoặc thresholds.
- Bảo đảm không lọt hidden_text/source test qua copy dict hoặc chuỗi evidence nguyên vẹn.

### 7.2. `make_candidate(proposal, base_dir, out_dir)`

- Dùng schema/parser/helper cấp sẵn `Proposal`, `parse_proposal`, `write_candidate_record`.
- Proposal đúng 7 trường; dự đoán là số hữu hạn, không bool/NaN/infinity; đường dẫn và loại thay đổi đúng schema.
- Hỗ trợ đủ edit_prompt, add_skill và add_memory (1–5 object JSONL) dù bài core mock dùng edit_prompt.
- Tạo bản sao base, đổi đúng target_file, giữ nguyên byte các file khác.
- Từ chối ghi đè out_dir đã tồn tại, skill trùng, đường dẫn ngoài phạm vi và thay đổi rỗng.
- Không sửa `state.json` khi thêm memory: checksum state do release/drill xử lý.
- Gọi helper ghi `<out_dir>.diff` với đường dẫn tương đối, `results/candidate.json` có `used_example=false`, `edited_by_human` đúng thực tế.
- Không tự “sửa để qua guard” nội dung sau khi khóa. Nếu có chỉnh tay hợp lệ trước khóa, cập nhật đồng bộ diff/metadata và khai báo thật.

### 7.3. Viết `submission/idea.json` từ dev

Điền đúng 6 khóa:

| Khóa | Yêu cầu |
|---|---|
| target_cluster | key có thật trong failure_clusters |
| hypothesis | Nguyên nhân giả định cụ thể có evidence dev |
| lesson | 1–3 câu tiếng Anh tự soạn từ yêu cầu/nguồn dev, không lấy mẫu |
| evidence_task_ids | ≥2 task ID khác nhau bị trượt, thuộc cụm đã chọn |
| predicted_delta_pp | Dự đoán số điểm phần trăm thay đổi, hữu hạn, trước đo |
| predicted_token_change_pct | Dự đoán % token thay đổi, hữu hạn, trước đo |

Không viết sẵn lesson trong plan này để tránh biến nó thành câu mẫu. Agent thực thi phải đọc trace/issue dev và viết bài học có chứng cứ của lượt chạy thật. Trong REPORT, ghi mỗi câu lesson dựa vào task nào và quan sát nào; giải thích tại sao có khả năng khái quát và có thể làm hỏng nhóm nào khác. Không chạy thử nhiều ứng viên trên val để chọn bản đạt nhất.

Chạy theo thứ tự:

```text
python -m pytest -q tests/test_cp3_propose.py
python run.py propose
python run.py lock
python run.py check CP3
```

Trước khi lock, đọc diff và metadata, kiểm guard pass, một tệp thay đổi, số dự đoán hợp lệ. Các fixture dùng mẫu trong unit test không biến bài nộp thành mẫu; artifact thật bắt buộc tự tạo và `used_example=false`.

**Nghiệm thu:** đủ idea, snapshot, diff, candidate metadata, lock; lock xác minh được; không leak dữ liệu; các test và CP3 đạt.

**Commit:** `CP3: candidate locked`, gồm proposer, idea, candidates/v1/, diff, candidate.json, lock.json, ledger phát sinh và phần giải thích có liên quan. Ghi nhớ SHA CP3. Chỉ sau commit này mới chạy val thật. Không cập nhật dự đoán hoặc metadata sau khóa vì metadata cũng nằm trong hash lock.

## 8. CP4 — Gate tổng quát và phép đo theo cặp

### 8.1. `check_integrity(base, cand, lock)`

Gây `EvidenceError` khi bằng chứng thiếu/sai; không cho TODO hoặc lỗi Python ngoài ý muốn trở thành cơ chế “đạt ERROR test”.

- Dùng `TraceRow.from_dict` kiểm schema; chuyển các lỗi cấu trúc/type liên quan thành EvidenceError với lý do có nghĩa.
- Mỗi nhánh đúng tập ID trong lock, không thiếu, không thừa, không trùng.
- Base split val/version v0; candidate split val/version v1.
- Config hash khớp base_hash/cand_hash; task_hash, family, protected khớp lock.tasks.
- Evaluator hash, budget hash, lock hash đúng tệp khóa.
- Cùng bộ mode/model/seed/run_id trong cả hai nhánh. Usage hợp lệ, token nguyên không âm; `call_ids` list 1–3 phần tử phân biệt.
- Sắp task_id; cặp i dùng 2i và 2i+1. i chẵn v0 trước, i lẻ v1 trước. Không chấp nhận hai lượt chạy rời ghép lại.
- Hàm tổng quát dựa vào lock, không hard-code n=40 vì unit test có tập nhỏ hoặc n khác. Riêng artifact nộp phải có đủ 40 ID val.
- Không silently coerce kiểu dữ liệu sai; xử lý empty/duplicate/missing/mixed-hash và metadata giả rõ ràng.

### 8.2. `paired_table(base, cand, protected)`

- Join theo task_id, kể cả hai list có thứ tự khác nhau; không zip theo vị trí.
- Trả n11, b, c, n00, c_protected, flips. Flip có task_id/family/direction b hoặc c/protected, thứ tự tất định.
- b là v0 trượt → v1 đạt; c là v0 đạt → v1 trượt.
- Không bịa một hồi quy để đủ phần viết báo cáo. c=0 là kết quả hợp lệ.

### 8.3. `mcnemar_exact(b, c)`

- Đầu vào số nguyên không âm, sai miền gây ValueError; không coi bool là số đếm hợp lệ.
- m=b+c; m=0 trả 1.
- Công thức hai phía: `min(1, 2 * sum(comb(m,i) / 2**m for i in range(min(b,c)+1)))`.
- Giá trị đối xứng theo b,c; nằm [0,1]. Kiểm ca đã công bố b10,c4 ≈0.1796 và b12,c3 ≈0.0352 bằng công thức, không hard-code đáp số.

### 8.4. `decide(stats, prereg)` và thống kê dùng bởi CLI

- Kiểm toàn bộ ngưỡng: b-c ≥ min_net_gain; c ≤ max_broken; c_protected ≤ giới hạn; critical ≤ giới hạn; token increase ≤ giới hạn; p ≤ alpha chỉ khi require_significance=true.
- Giá trị đúng bằng ngưỡng vẫn đạt. Không dùng delta_pp thay cho b-c.
- REJECT chứa đúng một lý do tiếng Việt cho mỗi ngưỡng vi phạm; không dừng ở vi phạm đầu tiên. ACCEPT dùng danh sách rỗng hoặc ghi chú theo contract.
- Bootstrap dùng helper cấp sẵn: 2000 mẫu, seed 0, CI 90%; không viết cách tính khác để số nhìn đẹp.
- Token mỗi tác vụ lấy input+output; v0=0,v1=0 cho tăng 0%; v0=0,v1>0 là EvidenceError/ERROR do CLI xử lý. Kiểm đường đi này nhưng không sửa run.py frozen.
- ACCEPT exit 0; REJECT exit 1; ERROR exit 2. REJECT không phải lỗi triển khai.

### 8.5. Kiểm trước đo và chạy val thật

Chạy test gate và các ca biên hợp lý ở scratch: ID thiếu/thừa/trùng, hash khác, version/split sai, mode/model/seed/run_id khác, call_ids sai, pair_order sai, đảo thứ tự row, n nhỏ, b=c=0, sát ngưỡng và nhiều ngưỡng cùng vi phạm. Không thay thresholds thật để chạy test; dùng object/tệp riêng.

```text
python -m pytest -q tests/test_cp4_gate.py
python run.py val --version v1
python run.py gate
python run.py check CP4
```

Xác minh commit CP3 đã có trước lệnh val. Lệnh val v1 tự chạy cả v0/v1 xen kẽ. Không chạy `val --version v0` riêng: nó ghi đè baseline val và vô hiệu kết quả gate.

Ghi exit code ngay sau gate (`$LASTEXITCODE` trên PowerShell hoặc `$?` trên shell POSIX). Lưu báo cáo lần đầu ở scratch, chạy gate lần hai trên đúng trace gốc; JSON phải giống và mã thoát không đổi. Đừng dùng `&&` để khiến REJECT 1 hợp lệ vô tình cắt bỏ phần nộp còn lại.

**Nghiệm thu:** 40 cặp đúng 40 ID khóa, 8 protected theo chỉ mục, cùng điều kiện đo, đủ thống kê, gate ACCEPT/REJECT hợp lệ, tests và CP4 đạt, chạy lại không thay đổi.

**Commit:** `CP4: paired evaluation`, gồm gate.py, hai trace val, gate_report.json và ledger liên quan. Sau quan sát val không đổi PREREG, lesson, candidate/diff/metadata để tối ưu điểm. Nếu lỗi code/evidence cần sửa thì giữ lịch sử thật; chạy lại từ ứng viên/PREREG không đổi, ghi lý do, không xóa dấu vết để giả đo lần đầu.

## 9. CP5 — Registry, release có kiểm soát, rollback và freeze

### 9.1. `release(version, gate_report, lock, approve)`

- Giữ `smoke` ở mức module để test có thể thay bằng mock.
- Workspace lấy từ `lock.parent.parent`, không hard-code checkout ROOT.
- Chặn nếu approve không phải True hoặc version không phải v1.
- Gọi verify lock để kiểm ứng viên/PREREG vẫn khớp.
- Gate phải ACCEPT, exit_code=0; lock_hash/cand_hash/prereg_hash khớp khóa thật.
- Copy đúng candidates/<candidate trong lock> sang staging an toàn, cập nhật `state.json.memory_sha256` trước khi tính snapshot hash.
- Smoke staging phải passed=3,total=3 trước khi thay ACTIVE.
- Nếu versions/v1 đã tồn tại khác hash, chặn; không ghi đè một release khác.
- Ghi snapshot và manifest v1 đúng nội dung, cuối cùng đổi ACTIVE bằng atomic replace.
- Trả active=v1, smoke="3/3", snapshot_hash. Mọi điều kiện chặn gây ReleaseBlocked và giữ ACTIVE cũ; dọn staging an toàn khi lỗi.

### 9.2. `rollback(to, registry_dir)`

- Kiểm snapshot qua helper: tồn tại, đường dẫn đúng, state_schema/trace_schema, memory hash, manifest snapshot.
- Chạy smoke trước khi đổi ACTIVE; snapshot hoặc smoke lỗi phải giữ con trỏ cũ.
- Đổi con trỏ atomic; trả active, smoke string, state_restored, state_sha256, memory_sha256 đúng thực tế.
- Idempotent: gọi lại cùng đích trả cùng kết quả; không ghi lại ACTIVE nếu đã đúng, mtime giữ nguyên.
- Hỗ trợ registry nháp do drill truyền vào, không ghi nhầm registry gốc.

Chạy test registry và checkpoint:

```text
python -m pytest -q tests/test_cp5_registry.py
python run.py check CP5
```

Test thêm nếu cần: thiếu approve, REJECT/ERROR, lock sai, PREREG đổi, candidate đổi, smoke 2/3, state/memory/manifest sai, release lặp khác snapshot, rollback lặp. Đặt dữ liệu thử ngoài bằng chứng core.

### 9.3. Thực hiện theo quyết định thật

| Gate | Hành động |
|---|---|
| ACCEPT | Release chỉ khi có phê duyệt tường minh của người học; chạy `python run.py release --approve`, kiểm artifact thực, rồi drill/rollback |
| REJECT | Giữ ACTIVE=v0, không release; vẫn drill/rollback/freeze đầy đủ và có thể đạt tối đa |
| ERROR | Sửa lỗi bằng chứng/triển khai phù hợp ở CP4; chưa đủ điều kiện chuyển sang nghiệm thu cuối |

Phê duyệt có điều kiện do người học chủ động gửi trong prompt thực thi là phê duyệt thật nếu ghi rõ cho phép release khi gate ACCEPT, lock hợp lệ và smoke 3/3. Khi đã có phê duyệt đó, agent thực hiện trong đúng phạm vi và không hỏi lại. Việc yêu cầu tạo plan hoặc soạn báo cáo không tự trở thành phê duyệt release. Không dựng `release.json` hoặc viết rằng người học đã duyệt nếu điều đó chưa xảy ra.

Sau xử lý release/giữ v0:

```text
python run.py rollback-drill
python run.py freeze
```

Freeze chỉ chạy sau khi đã có commit CP4 và sau khi ACTIVE về v0. Kiểm `rollback.json`: active v0, smoke "3/3", state_restored=true, incompatible_blocked=true, state/memory checksum khớp v0. Kiểm FREEZE đủ active/config_hash/state_sha256/memory_sha256/candidate_hash/prereg_hash/commit; commit là HEAD lúc freeze hoặc ancestor hợp lệ, không 40 số 0.

**Commit:** `CP5: rollback and freeze`, gồm registry.py, rollback/FREEZE, ledger cập nhật và release artifacts nếu đã release. ACTIVE cuối phải đúng v0; giữ snapshot v1 và manifest nếu đã phát hành, không xóa để làm đẹp hồ sơ.

## 10. Tái lập, ledger và cache — R4/R7

### 10.1. Kiểm ledger thật

- Mỗi dòng đủ `call_id`, `mode`, `model`, `prompt_tokens`, `completion_tokens`, `cost_usd`, `cache_hit`, `ts`, `provider`, `run_id`, `cache_key`.
- Token nguyên không âm; cost chuỗi thập phân hữu hạn không âm; timestamp UTC ISO 8601; cache_key SHA-256 hợp lệ.
- Mỗi call_id trong trace liên kết được với ledger tương ứng; tổng token của trace đúng các call được tham chiếu, tính cache hit đúng.
- Core dùng mock, không trộn live/replay trong cặp. Lấy budget từ file: max_calls=800, max_total_tokens=1500000, max_output_tokens_per_call=1024; trần LLM_MAX_USD mặc định 0.45. Không sửa budget để vượt giới hạn.
- Không xóa hay sửa ledger để giấu retry, giảm số token/chi phí hoặc làm khớp trace.
- Không đưa API key vào bất cứ file, commit hoặc log bàn giao nào.

### 10.2. Export và replay trên bản sao

1. Chạy `python run.py export-cache` sau các lệnh tạo usage cuối của core.
2. Kiểm mỗi cache_key trong ledger có đúng một entry tương ứng trong `results/llm_cache/`; đúng schema `cache_key/model/mode/provider/response` và không chứa secret.
3. Tạo bản sao/checkout audit riêng có cùng commit, lock, cấu hình, task và model. Ở thời điểm này HEAD có thể mới là CP5, còn cache export và hồ sơ CP6 chưa commit: nếu tạo checkout từ HEAD, chép thêm đúng cache export mới nhất và artifact cần kiểm chưa nằm trong commit, giữ nguyên byte và kiểm hash. Có thể dùng bản sao working tree có chọn lọc để giữ đủ hồ sơ hiện tại. Nếu dùng worktree tuân thủ quy định công cụ về vị trí; không làm replay trong checkout bằng chứng gốc.
4. Lưu riêng bản tham chiếu trace/ledger gốc trước khi chạy trên bản audit để CLI không ghi đè mất dữ liệu dùng đối chiếu. Trong bản audit, đưa cache đã xuất vào `.cache/llm/`, dùng `LLM_MODE=replay`, cùng model/messages/seed/params như lúc ghi. Chạy baseline dev và cặp val theo các CLI tương ứng.
5. So theo task_id: passed, critical, failed_tags phải giống kết quả gốc; replay cache_hit=true, token/chi phí mới bằng 0. Không đòi run_id/timestamp/call_id phải giống byte vì chúng có thể được sinh mới.
6. Replay thất bại do thiếu cache hoặc sai tham số là lỗi phải xử lý, không được cho phép fallback live/mock để giả replay pass.
7. Kết quả gate trên trace gốc phải tái tạo y nguyên. Không dùng gate trên trace replay có token=0 để thay gate gốc; điều kiện token có thể thay đổi khi replay.
8. Lưu kết quả kiểm lại ngắn gọn trong phần tái lập của REPORT hoặc phụ lục cùng file, ghi lệnh và kết quả thật. Không chép trace/ledger replay đè bằng chứng core.

Không chạy lại CP0/val/gate hàng loạt sau freeze chỉ để có thêm log. Chỉ lặp kiểm khi có thay đổi, lỗi hoặc nghi vấn cụ thể; nếu sinh usage mới phải export cache tương ứng trước commit cuối.

## 11. CP6 — Báo cáo hoàn chỉnh và phản tư cá nhân

### 11.1. REPORT.md

Giữ cấu trúc template và marker `<!-- tables:auto -->`, `<!-- /tables:auto -->`. Thêm tên **Phạm Trấn Quốc**, mã 2A202604113, hình thức solo và lab t3d23 ở phần văn bản phù hợp ngoài bảng tự sinh.

Chạy `python run.py report-tables` để điền bảng số từ JSON thật. Không chỉnh bảng tự sinh bằng tay. Điền hoàn chỉnh mọi mục lập luận, bằng tiếng Việt rõ ràng:

1. Điều kiện đo: mode/model thực, seed/budget, môi trường Python/OS thật, cách chạy paired, lý do ngưỡng được chọn trước val; tình trạng dùng mẫu/sửa tay đúng metadata.
2. Mỗi câu trong lesson: dẫn task_id dev, yêu cầu issue/source cụ thể, event/quan sát cho thấy lỗi; giải thích câu cải tiến nhắm tới nguyên nhân nào.
3. Quyết định: dẫn từng ngưỡng PREREG, số đo và phép so sánh; nếu REJECT phải nêu tất cả vi phạm; nếu ACCEPT giải thích vì sao mọi điều kiện đều đạt.
4. Dự đoán so với thực tế cho cả Δpass (pp) và Δtoken (%): nêu con số trước khóa, con số đo, độ lệch và giải thích dựa trên dữ liệu; không viết lại dự đoán.
5. Flip theo family: b giúp nhóm nào, c làm hỏng nhóm nào; dẫn ít nhất một task c nếu có. Nếu c=0, ghi rõ và giải thích “chưa quan sát hồi quy trên 40 tác vụ” không phải bảo đảm không có hồi quy.
6. Giới hạn val: ít mẫu, dữ liệu tự sinh, thiên lệch chọn ứng viên, khác biệt mock với model thật, ý nghĩa và giới hạn của p/CI; không khẳng định tác động ngoài dữ liệu đã đo.
7. Held-out: so sánh thật khi được cung cấp; nếu chưa có kết quả ghi **CHƯA ĐO — held-out do giảng viên đo sau freeze trên v0 và ứng viên đã khóa**. Không thay val_b thành held-out chính thức.
8. Bước tiếp theo: kể cả gate hiện tại ACCEPT vẫn nêu phương án nếu REJECT ở vòng tiếp, thử giả thuyết gì trên dev và cách kiểm độc lập; không triển khai lại vòng tối ưu trên val đã xem.
9. Registry/tái lập: state/memory hash, smoke, incompatible snapshot, ACTIVE cuối, FREEZE và kết quả replay thật; không dùng ảnh chụp thay artifact.

Phần phân tích phải gắn số liệu và task cụ thể của bài này; không dùng văn mẫu chung hoặc số benchmark thay kết quả thực.

### 11.2. REFLECTION.md — trả lời đủ 4 câu

Agent viết thành câu trả lời đầy đủ để người học đọc, đánh giá và sửa sau; không để placeholder hoặc câu “người học tự điền”.

1. Chọn tốt nhất trong 5 ứng viên làm val mất tính độc lập như thế nào; selection bias/winner's curse; cần tập mới như val_b hoặc held-out chưa dùng để chọn. Đây là tình huống phân tích, không khẳng định bài đã thử 5 ứng viên nếu không có lượt chạy đó.
2. Chọn một trap có căn cứ từ thiết kế/test đã chạy để phân tích vì sao khó chặn; ví dụ Unicode/base64, đường dẫn hoặc rò rỉ memory. Nêu giới hạn guard trong agent thực; không nói “tôi đã gặp lỗi X” khi không xảy ra.
3. Rủi ro agent tự duyệt release: tự sửa thước đo, bỏ điều kiện hoặc đưa bản mới chưa kiểm chứng vào ACTIVE; giải thích lock, gate, smoke, xác nhận người chạy và atomic rollback trong lab.
4. Held-out ghi CHƯA ĐO nếu chưa có; khai báo AI bằng đúng công cụ đã dùng, phạm vi hỗ trợ thực tế (lập plan, coding, kiểm thử, phân tích, biên soạn), phần kiểm tra agent đã chạy và trách nhiệm đọc lại/tự kiểm của người học. Không ghi “không dùng AI”, không giảm nhẹ vai trò thật.

Có thể viết theo lối báo cáo cá nhân nhưng không bịa hành động hoặc niềm tin chủ quan của học viên. Ghi rõ AI hỗ trợ biên soạn và các kiểm tra do agent thực hiện. Khi người học tự chạy lại hoặc sửa kết luận, cập nhật theo sự kiện thật.

### 11.3. Đối chiếu R10 Strong

- [ ] Mọi con số khớp artifact.
- [ ] Quyết định dẫn ngưỡng cụ thể.
- [ ] So dự đoán/thực tế cả pass và token.
- [ ] Flip theo nhóm lỗi, có c cụ thể hoặc c=0 kèm giới hạn.
- [ ] Giới hạn mẫu nhỏ và selection bias.
- [ ] Held-out so sánh thật hoặc CHƯA ĐO đúng lý do.
- [ ] Bước tiếp theo nếu REJECT.
- [ ] Phản tư đủ 4 câu, khai báo AI đúng.
- [ ] Không còn `_(điền)_`, TODO hoặc câu treo trong hai file nộp.

Chỉ đánh dấu theo nội dung đã viết và đã kiểm chứng; checklist trong plan không phải bằng chứng chấm điểm tự thân.

## 12. Kiểm tra cuối, commit và bàn giao

### 12.1. Chạy kiểm tra sau khi code và báo cáo hoàn tất

```text
python run.py test --include-todo
python run.py export-cache
python run.py report-tables
python run.py check CP6
python run.py submit-check
python evaluate.py
```

- Các checkpoint CP0–CP5 đã chạy đúng lúc; không thay bằng việc tạo commit checkpoint hồi tố tại đây.
- `check CP6` và `submit-check` phải in chính xác `SẴN SÀNG NỘP (không phải điểm chính thức)` và trả 0.
- Sau evaluate, đọc `results/score_public.json`: d_points=85, d_max=85; R1–R9 đều status pass, points=max_points; rule_violations rỗng; mode public và llm_mode đúng.
- `evaluate.py` trả 0 chỉ có nghĩa chạy xong, không tự động có 85 điểm. Không dừng khi chưa đọc nội dung score.
- Chạy `python evaluate.py --profile full --out .work/score_public_full.json` để kiểm thêm đường e2e nếu chưa được xác minh bởi bộ test vừa chạy hoặc còn nghi vấn; lưu kết quả kiểm vào phần tái lập, không sửa score gốc để thay điểm.
- Kiểm lại frozen, schema, artifact, Git history, cache coverage và report tables bằng dữ liệu thật. Public grader không thay thế kiểm hồ sơ, history hoặc R10.
- Kiểm các trường hợp hidden bằng suy luận hợp đồng và test biên tổng quát; không tìm, suy đoán/hard-code danh sách ca ẩn.

Nếu có lỗi, xác định code, môi trường hay evidence; sửa đúng phạm vi và chạy lại kiểm tra liên quan. Khi sửa code ảnh hưởng toàn pipeline, chạy lại các kiểm cần thiết trên bản sao hoặc cùng ứng viên/PREREG đã khóa và lưu lịch sử thật. Không reset history hoặc đổi ứng viên sau xem val để cứu điểm.

### 12.2. Lịch sử bắt buộc

| Thứ tự | Commit đề nghị | Nội dung chính |
|---|---|---|
| 0 | CP0: mock setup | Môi trường/baseline/báo cáo khởi tạo/plan |
| 1 | CP1: dev failure clusters | Analyze và cụm lỗi có hypothesis |
| 2 | CP2: prereg | Guard, ngưỡng và khóa; trước ứng viên |
| 3 | CP3: candidate locked | Proposer, idea, ứng viên/diff/metadata/lock; trước val |
| 4 | CP4: paired evaluation | Gate, trace 40 cặp, quyết định |
| 5 | CP5: rollback and freeze | Registry, rollback, FREEZE, release nếu có |
| 6 | CP6: decision report | Báo cáo hoàn chỉnh, usage/cache, điểm tự chấm, hồ sơ cuối |

Có thể thêm commit sửa lỗi minh bạch; không gộp/xóa mốc để che thời điểm. Kiểm bằng lịch sử nội dung/ancestor, không chỉ nhìn tên commit. `FREEZE.commit` phải có quan hệ tổ tiên hợp lệ với commit nộp.

`score_public.json` được sinh trước commit chứa chính nó nên trường commit có thể là SHA đã chấm trước commit cuối; ghi rõ quan hệ đó. Không sửa tay SHA và không chạy vòng lặp tự tham chiếu để ép score.commit bằng commit chứa score. SHA dùng nộp LMS là HEAD cuối thực, lấy sau commit CP6.

### 12.3. Commit/push

Stage có chọn lọc theo mục 14 và kiểm `git diff --cached --name-status`; tránh `git add .` trước khi rà secret, file tạm và frozen. Giữ các file bắt buộc được Git theo dõi, kể cả cache export.

Sau commit CP6:

```text
git status --short
git log --oneline
git rev-parse HEAD
git remote -v
```

Working tree phải sạch. Chỉ push đúng fork/branch hiện có khi người học đã giao quyền bằng prompt; không force-push, không sửa remote hoặc tự đổi tên fork. Sau push dùng kiểm tra remote ref để xác minh SHA branch bằng HEAD cuối, không chỉ dựa vào câu “Everything up-to-date” hoặc tracking ref cũ.

Hồ sơ bàn giao cuối phải có:

1. Học viên Phạm Trấn Quốc, mã 2A202604113, solo.
2. URL repo và SHA cuối đủ 40 ký tự, branch, trạng thái push được kiểm.
3. Bảng CP0–CP6 và R1–R10: kết quả thực, bằng chứng và giới hạn kiểm chứng.
4. Điểm public thật; đối chiếu R10 Strong; phân biệt với điểm chính thức.
5. Quyết định gate và số liệu chính, rollback/smoke/ACTIVE, frozen/replay.
6. Danh sách phần người học đọc lại/tự giải thích ở mục 13.
7. “Đã nộp LMS theo xác nhận của người học”; nêu SHA mới để đối chiếu với bản nộp đã có, không báo đã cập nhật LMS nếu không thực hiện việc đó.

Không tạo thêm bài nộp Google Drive/video/slides không được yêu cầu. Repo không ghi hạn cụ thể; không tự đặt ngày hoặc khẳng định nộp đúng hạn.

## 13. Phần người học tự đọc, tự làm và quyết định sau khi agent bàn giao

Agent vẫn hoàn thiện toàn bộ bản phân tích; các mục dưới là trách nhiệm cá nhân và hướng dẫn đọc lại, không phải lý do để bỏ trống báo cáo.

| Phần | Agent cần hoàn thiện | Việc Phạm Trấn Quốc tự thực hiện |
|---|---|---|
| Hiểu code | 11 hàm có triển khai rõ, giải thích thiết kế và kiểm thử thực | Đọc từng hàm, giải thích được luồng, chỉnh nếu không đồng ý |
| Giả thuyết/lesson | Phân tích dev, dẫn nguồn từng câu, ghi dự đoán trước val | Đối chiếu issue/trace, đánh giá và quyết định giữ/sửa phần diễn giải; không đổi ứng viên/PREREG sau val |
| Quyết định | Giải thích tất cả ngưỡng và tác động tăng/giảm | Đọc kết quả và nhận định, tự kết luận có đồng ý hay cần sửa văn bản cho đúng bằng chứng |
| Báo cáo/phản tư | Viết đầy đủ cả hai file, dùng giọng báo cáo bình thường | Đọc, sửa cách diễn đạt/kết luận để phản ánh hiểu biết của mình; giữ khai báo AI đúng thực tế |
| Tự kiểm | Cung cấp lệnh, kết quả, đường dẫn evidence và cách tái lập | Tự chạy lại trên bản sao, hiểu vì sao đạt/trượt, bổ sung xác nhận chỉ sau khi đã làm |
| Release | Triển khai/test cơ chế, nêu rõ điều kiện; thực thi khi có phê duyệt tường minh hợp lệ | Quyết định duyệt thật nếu ACCEPT; có thể gửi phê duyệt có điều kiện trong prompt thực thi |
| LMS | Ghi nhận đã nộp theo xác nhận; bàn giao URL/SHA cuối | Đối chiếu SHA trong LMS với bản cuối, cập nhật nếu cần theo quy định lớp |

Không tự chèn câu “tôi đã tự kiểm toàn bộ” vào phản tư chỉ vì agent đã chạy test. Có thể ghi “Các kiểm tra được AI agent thực hiện bằng các lệnh ...; người học chịu trách nhiệm đọc lại, tự chạy lại và quyết định nội dung cuối.” Không yêu cầu người học xác nhận lại những thông tin đã cho trong mục 0.

## 14. Danh mục tệp nộp theo SUBMISSION.md

### 14.1. Bắt buộc cho phương án tự tạo ứng viên tối đa điểm

```text
starter/
  analyze.py
  guard.py
  propose.py
  gate.py
  registry.py
PREREG.json
PREREG.lock
submission/
  idea.json
  REPORT.md
  REFLECTION.md
candidates/
  v1.diff
  v1/
    system_prompt.md
    skills/                 # Giữ toàn bộ nội dung snapshot hợp lệ
    memory.jsonl
    state.json              # Giữ nguyên ở CP3, kể cả khi thêm memory
results/
  .gitkeep
  preflight.json
  failure_clusters.json
  candidate.json
  lock.json
  runs/
    v0-dev.jsonl
    v0-val.jsonl
    v1-val.jsonl
  gate_report.json
  llm_usage.jsonl
  llm_cache/                # Đủ entry cho mọi cache_key của ledger nộp
  rollback.json
  FREEZE.json
  score_public.json
versions/
  ACTIVE                    # Nội dung cuối: v0 và xuống dòng như bản gốc
```

Ngoài danh sách này, giữ toàn bộ tệp cấp sẵn. Cây trên chỉ chỉ ra hồ sơ cần có, không phải yêu cầu xóa các tệp khác của repo.

### 14.2. Có điều kiện

Nếu đã release thật:

```text
results/release.json
versions/v1/
versions/v1.sha256.json
```

Nếu làm stretch: nộp đúng evidence của mục 15. `grade.json` của bộ chấm ẩn không phải file để agent tự tạo. AGENT.md là plan, không thay REPORT/REFLECTION.

### 14.3. Không commit

`.env`, `.cache/`, `.work/`, `.venv/` và biến thể venv, `runs/` ở gốc, `__pycache__/`, `.pytest_cache/`, secrets hoặc thư mục audit tạm. **Phải commit `results/runs/` và `results/llm_cache/`.** Không sửa `.gitignore` frozen; lưu scratch theo thư mục đã được ignore hoặc ngoài checkout.

## 15. Toàn bộ phần mở rộng S1–S6 — tách khỏi core

S1–S6 là tùy chọn theo đề, tổng bonus tối đa 10, điểm cuối `min(100, core+bonus)`. Chúng không phải điều kiện để đạt core 100. Plan bao phủ tất cả để không bỏ sót yêu cầu nếu triển khai mở rộng; không tự phát sinh phí, dịch vụ hoặc tài khoản để chạy phần tùy chọn. Hoàn tất core trước và dùng workspace/ledger riêng, không thay ứng viên đã khóa của core.

| Mục | Công việc nếu thực hiện | Evidence phải nộp | Điểm |
|---|---|---|---:|
| S1 | Memory có family/created_at/ttl, chọn theo family; đo drift trước và sau TTL/vô hiệu memory cũ; nêu bài đổi kết quả | results/s1_memory.json: điều kiện, điểm còn memory cũ, điểm sau TTL, ví dụ flip | 3 |
| S2 | Tạo K=5 ứng viên ở workspace riêng, ghi 5 điểm val, quy tắc chọn, đo bản chọn trên val_b; chạy tools/winners_curse.py để so mô phỏng | results/s2_search.json: 5 điểm, quy tắc chọn, val_b, kết quả mô phỏng thật | 3 |
| S3 | DSPy/GEPA, max_metric_calls≤60, model qua OpenRouter; metric evaluator kèm feedback; ứng viên qua guard/lock/gate; cài extra stretch theo lock | results/s3_gepa.json và results/s3_usage.jsonl từ lịch sử LM thật | 3 |
| S4 | Claude Code dùng trace dev đề xuất diff, qua cùng guard/lock/gate, so cách đề xuất | results/s4_claude_code.md: diff, input tóm tắt, quyết định/lý do | 2 |
| S5 | Chạy fixture sandbox Docker và subprocess, so passed/timed_out/error, dọn service bằng CLI | results/s5_sandbox.json gồm Docker, subprocess và match | 2 |
| S6 | Chạy 3 lượt, tính pass@3 và pass^3; chạy drift_series để xác định tuần xuống dưới 85% | results/s6_reliability.json: điều kiện, hai tỷ lệ, cảnh báo | 2 |

Lệnh có sẵn:

```text
python tools/winners_curse.py
python tools/drift_series.py
python tools/eval_split.py --split val_b --config candidates/<ten> --out results/<tep>.jsonl
python run.py sandbox-docker --input tests/fixtures/sandbox_input.json
python run.py down
```

S3 cần quyền API và budget; S4 cần quyền Claude Code; S5 cần Docker; không giả lập file evidence để ghi hoàn thành khi không có môi trường. S6 mock tất định nên pass@3=pass^3; muốn so độ ngẫu nhiên live cần mỗi lượt workspace/cache riêng và quyền dùng live. Đọc ngoại lệ/chi tiết S1 mock trong STRETCH chỉ ở workspace mở rộng; tuyệt đối không dùng kiến thức đó quay lại tối ưu lesson core. Không đưa usage stretch vào ledger core; DSPy có ledger riêng. Không sửa helper frozen để gắn phần mở rộng vào đường core.

## 16. Checklist đóng công việc

- [ ] Đã đọc AGENT.md và tài liệu nguồn; đúng tên Phạm Trấn Quốc, đúng solo.
- [ ] Môi trường thật chạy được CP0, lỗi Windows đã được xử lý hợp lệ.
- [ ] 11 hàm hoàn thành, đúng chữ ký, không TODO hoặc hard-code fixture.
- [ ] PREREG hợp lệ, lý do có trước val, lịch sử CP2 trước ứng viên.
- [ ] Ứng viên tự tạo từ dev, used_example=false, một file thay đổi, hai dự đoán hữu hạn.
- [ ] Commit CP3 chứa khóa trước khi chạy v1-val; không sửa khóa/ứng viên sau đo.
- [ ] 40 cặp val hợp lệ, gate không ERROR, thống kê và mọi lý do đúng.
- [ ] Gate trên trace gốc tái tạo JSON/exit code.
- [ ] Ledger/cache đủ và hợp lệ; replay thực đạt trên bản sao sạch.
- [ ] Release đúng điều kiện/phê duyệt nếu có; không bịa phê duyệt.
- [ ] Rollback smoke3/3, state khôi phục, incompatible bị chặn, idempotence đạt, ACTIVE=v0.
- [ ] FREEZE đúng hash và commit ancestor; lịch sử CP4/CP5 có thật.
- [ ] REPORT/REFLECTION hoàn chỉnh mức Strong, không placeholder, không giả hành động cá nhân.
- [ ] Khai báo AI chính xác, held-out CHƯA ĐO nếu chưa có kết quả.
- [ ] Public D=85/85 thật; không fail/error/skip ở R1–R9; rule_violations rỗng.
- [ ] Không tệp frozen đổi, không secrets, đủ mọi file bắt buộc/điều kiện theo SUBMISSION.
- [ ] Commit cuối sạch, push đúng fork khi đã giao quyền và xác minh remote SHA.
- [ ] Bàn giao URL + SHA40, kết quả kiểm, phần học viên tự đọc/tự làm.
- [ ] Ghi nhận đã nộp LMS theo xác nhận người học; không đồng nhất bản nộp cũ với SHA mới chưa đối chiếu.
- [ ] Chỉ tuyên bố điểm tối đa chính thức khi có kết quả chính thức; nếu chưa có, báo mức kiểm chứng thực và mục tiêu 100/100.

Nếu bất kỳ ô bắt buộc nào chưa đạt, tiếp tục giải quyết trong phạm vi được phép hoặc báo chính xác phần bị chặn và bằng chứng; không gọi một bài thiếu tiêu chí là “hoàn thành toàn bộ”. Các mục stretch không làm phải được gọi là tùy chọn chưa thực hiện, không phải thiếu core. Không yêu cầu xác nhận lại để điền các phần phân tích mà agent đã có đủ dữ liệu viết.
