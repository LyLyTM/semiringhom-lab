# semiringhom-lab

Đếm đồng cấu đồ thị trong semiring nào thì còn "đếm" được? Với mẫu
`F` và đồ thị đích `G`, `hom(F, G)` là số ánh xạ bảo toàn cạnh từ
`F` vào `G`. Trong các số tự nhiên, các số đếm này phân biệt mọi đồ
thị tới đẳng cấu (Lovász). Nhưng nếu semiring yếu hơn — chỉ biết
*có hay không* (Boolean), chỉ đếm tới một trần `k`
(`min(k, .)`), hay chỉ biết số đếm modulo `p` — thì bao nhiêu đồ
thị sụp thành một? Lab trả lời bằng **census exact** trên mọi lớp
đẳng cấu đồ thị đơn tối đa 5 đỉnh (11 lớp ở n=4, 34 lớp ở n=5),
mẫu tối đa 4–5 đỉnh, cộng các ví dụ regular/có trọng số được đặt
tên. Mọi số đếm là `int`/`Fraction` exact, thư viện chuẩn Python
thuần, không phụ thuộc ngoài.

Nguồn cảm hứng: Sophie Brinke, Anuj Dawar, Benedikt Pago,
*Weighted Homomorphism Counts and Semiring Semantics: What Makes a
Count Count?*, arXiv:2612.39923 (nộp 23/12/2026). Lab chỉ đọc
abstract; hình thức hoá dưới đây là của lab, không tái lập các
định lý của tác giả (tính chất đại số cần và đủ của semiring để
không phân biệt được bằng đồng cấu treedepth/treewidth bị chặn
khớp logic bậc nhất ngữ nghĩa semiring, phân biệt mọi đồ thị tới
đẳng cấu, bảo toàn truy vấn đồng cấu từ semiring mạnh xuống yếu).
Các khẳng định đó là của tác giả, lab không kiểm chứng chúng.

## Hình thức hoá

Đồ thị đơn, không khuyên. Chữ ký của đích `G` theo họ mẫu `F` và
một *góc nhìn semiring* là vectơ `view(hom(F, G))`. Các góc nhìn:
đồng nhất (N, đếm thật), Boolean `x -> x > 0`, bị chặn
`x -> min(k, x)` (semiring bị chặn có cộng/nhân bị chặn tại `k`),
và modulo `x -> x mod p`. Boolean và bị chặn là đồng cấu semiring
từ N xuống, nên chữ ký bằng nhau trong N thì bằng nhau ở mọi góc
nhìn yếu hơn; census đo chiều ngược lại hỏng tới đâu: số lớp chữ
ký và số cặp đồ thị không đẳng cấu nhưng trùng chữ ký. Họ mẫu:
sao (liên thông treedepth ≤ 2), đường đi, cây, đầy đủ, chu trình,
mọi đồ thị ≤ 4/5 đỉnh. Đích có trọng số đỉnh hữu tỉ: số đếm có
trọng số của một ánh xạ là tích trọng số các đỉnh ảnh; trọng số
âm rời khỏi thế giới semiring và có thể triệt tiêu nhau.

## Phát hiện chính (benchmark 10 bảng, ~24 giây)

- **N đếm được, Boolean gần như mù**: mẫu ≤ 4 đỉnh phân biệt đủ
  34/34 lớp ở n=5 trong N, nhưng Boolean chỉ còn 4 lớp chữ ký,
  193/561 cặp trùng nhau (lớp lớn nhất 15 đồ thị). Thêm mẫu tới
  5 đỉnh Boolean chỉ lên 6 lớp, vẫn 177 cặp trùng — tồn tại đồng
  cấu chỉ thấy được "có cạnh / có tam giác / có K4 / có K5", không
  thấy cấu trúc còn lại. Ở họ cây Boolean còn tệ hơn: 2 lớp,
  528/561 cặp trùng (chỉ phân biệt đồ thị rỗng với đồ thị có cạnh).
- **Đếm bị chặn tại 2 không hơn Boolean chút nào**: cap1 = cap2 =
  Boolean trên cả hai census (4 lớp, 193 cặp ở n=5), và các ngưỡng
  trần đi thành cặp — cap(2j-1) và cap(2j) cho cùng phân hoạch
  mọi j tới 16, vì các số đếm phân biệt được trong census đều
  chẵn hoặc bằng n. Muốn phân biệt đủ 34 lớp ở n=5 cần trần
  k = 33; cap8 vẫn còn 77 cặp trùng, cap16 còn 10, cap32 còn
  đúng 1 cặp. Trần đếm phải lớn cỡ số đếm thật mới có tác dụng.
- **Modulo 2 mù hoàn toàn, modulo 7 thấy hết**: chữ ký mod 2 của
  mọi đồ thị n=4 và n=5 đều giống hệt nhau (1 lớp, 561/561 cặp
  trùng ở n=5) dù mẫu tới 4 đỉnh; mod 3 còn 30 cặp trùng, mod 5
  còn 3, mod 7 phân biệt đủ 34/34. Tính chẵn lẻ của số đồng cấu
  không chứa thông tin nào về đích ở quy mô census này.
- **Họ mẫu quyết định không kém semiring**: trong N, cây ≤ 5 đỉnh
  và đường đi ≤ 6 đỉnh đã phân biệt đủ 34 lớp ở n=5, nhưng sao
  ≤ 6 (treedepth ≤ 2 liên thông) còn 3 cặp trùng — đúng bằng số
  cặp cùng dãy bậc, vì chữ ký sao là các mô-men bậc
  `Σ d(v)^j`. Đồ thị đầy đủ còn 19 cặp trùng, chu trình 3–6 còn
  1 cặp. Mẫu ≤ 3 đỉnh đã phân biệt 32/34 lớp; mẫu rời nhau không
  thêm thông tin nào so với mẫu liên thông ≤ 4 ở mọi góc nhìn
  kiểm tra (số đếm mẫu rời là tích số đếm thành phần).
- **Census nhỏ gây ảo giác**: cây phân biệt hết ở n=5 nhưng mù
  trước cặp regular kinh điển C6 và 2K3 — mọi cây ≤ 5 đỉnh cho
  cùng số đếm (6, 12, 24, 48, 48, 96, 96, 96), vì đích
  2-regular 6 đỉnh nào cũng vậy. Chu trình thấy ngay: hom(C3, .)
  là 0 so 12, hom(C5, .) là 0 so 60. Phân biệt "mọi đồ thị" cần
  mẫu có chu trình, không chỉ cây.
- **Một đỉnh có trọng số phá mù cây, nhưng sao vẫn mù**: đặt trọng
  số 2 cho một đỉnh (còn lại 1) ở cả C6 và 2K3, 3/8 cây ≤ 5 đỉnh
  cho số đếm có trọng số khác nhau và đường đi khác nhau từ P4
  trở đi, nhưng mọi sao vẫn trùng (mô-men bậc có trọng số bằng
  nhau: đỉnh nặng bậc 2, hàng xóm trọng số 1 ở cả hai). Trọng số
  3/2 cũng vậy. Trọng số làm lộ cấu trúc mà đếm thường che, đúng
  hướng bài báo mở rộng sang đồ thị có trọng số.
- **Trọng số âm triệt tiêu**: K2 với trọng số (1, -1) có chữ ký
  sao (0, -2, 0, -2, 0, -2) — số đếm bằng 0 dù đồng cấu tồn tại,
  điều semiring không âm không bao giờ làm được. P3 trọng số
  (1, -1, 1) và K2 trọng số (2, -1) có chữ ký sao giống hệt nhau
  (1, -4, -2, -10, -14, -34): ngoài semiring, hai đích khác hẳn
  nhau có thể không phân biệt được ngay cả khi đếm exact.
- **Bão hoà trần dưới blow-up**: hom(P_j, K_{t,t}) = 2 t^(j-1)
  tăng hình học, nhưng cap8 làm mọi đường đi từ P3 trở đi bằng
  nhau ngay tại t=3, và tại t=4 toàn bộ chữ ký đường đi cap8 là
  (8, 8, 8, 8, 8, 8). Đích lớn hơn không giúp góc nhìn bị chặn;
  nó chỉ đẩy mọi số đếm qua trần nhanh hơn.
- **Đọc ngược bất biến từ bốn số đếm**: hom(K1) = n, hom(K2) = 2m,
  hom(K1,2) = Σ d(v)^2, hom(K3) = 6·(#tam giác) — khớp exact trên
  cả 45 lớp census. Đếm thật chứa thông tin định lượng; các góc
  nhìn yếu đánh mất đúng phần định lượng đó.

## Chạy

```bash
python3 -m unittest discover -s tests   # 20 test
python3 -m benchmarks.bench             # 10 bảng census, ~24 giây
```

## Giới hạn

Chỉ đọc abstract của bài báo; định nghĩa chính xác của ngữ nghĩa
semiring cho logic bậc nhất, treedepth/treewidth bị chặn và điều
kiện đại số cần/đủ của tác giả chưa được đối chiếu toàn văn.
Census đích tối đa 5 đỉnh nên các ngưỡng (trần 33, mod 7) là số
liệu quy mô nhỏ, không phải định lý; cặp C6/2K3 cho thấy kết luận
census nhỏ không tự động nâng lên đồ thị lớn. Trọng số chỉ ở đỉnh
đích, chưa có trọng số cạnh/mẫu hay semiring nhiệt đới (min-plus).
Hướng tiếp: đọc toàn văn đối chiếu điều kiện đại số, census n=6
(156 lớp) bằng canonical form nhanh hơn, mẫu treedepth ≤ 3 đầy đủ
kèm cặp CFI, trọng số cạnh hữu tỉ, semiring tích N×Boolean và
min-plus, chữ ký modulo nguyên tố lớn theo n.

## English summary

Exact census of homomorphism-count signatures over counting and
weaker semiring views (Boolean, capped `min(k, .)`, modulo `p`):
all isomorphism classes of graphs on up to 5 vertices, patterns up
to 4–5 vertices, plus named regular and weighted examples. Natural
counts distinguish all 34 classes at n=5; the Boolean view keeps
only 4 signature classes (193/561 colliding pairs) and counting
capped at 2 is no better, with cap thresholds arriving in pairs and
full distinction only at cap 33. Mod-2 signatures are identical for
every graph in the census while mod 7 distinguishes everything.
Trees and paths distinguish all n=5 classes yet are blind to the
regular pair C6 vs 2K3, which cycles see immediately; one weighted
vertex breaks tree-blindness but not star-blindness, and negative
weights cancel to zero despite homomorphisms existing. Inspired by
Brinke, Dawar & Pago, arXiv:2612.39923 (abstract only; the lab's
formalisation is its own). Pure standard library; 20 tests,
10-table benchmark.

MIT License. Tác giả: Ly Ly.
