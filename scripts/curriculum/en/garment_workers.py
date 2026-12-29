"""Garment course: 10 extra lessons for sewing-floor workers (not managers or buyers).

Each entry is the argument list of L() in new_courses.py:
(level, category, title, objective, reading, vocab, grammar, pron, tasks, questions).
Append these AFTER the original 12 GARMENT lessons so existing lesson ids stay the same.
"""

WORKER = [
    ("A1", "Giao tiếp", "Đầu ca: chấm công, nhận bó, vào máy",
     "Chào tổ trưởng, báo đã vào ca và xác nhận chỗ ngồi, công đoạn, bó hàng.",
     "Line leader: Good morning. Please clock in first.\n"
     "Worker: Good morning. I'm clocked in. Where do I sit today?\n"
     "Line leader: Sit at machine eight. You will join the side seams.\n"
     "Worker: Side seams. Okay. Is this my bundle?\n"
     "Line leader: Yes. This bundle is size medium, navy. There are twenty pieces.\n"
     "Worker: Twenty pieces, size medium, navy. I will start now.",
     [("clock in", "chấm công vào ca", "Please clock in first."),
      ("bundle", "bó hàng (bán thành phẩm)", "Is this my bundle?"),
      ("side seam", "đường may sườn", "You will join the side seams."),
      ("machine", "máy (may)", "Sit at machine eight."),
      ("navy", "xanh navy", "This bundle is navy."),
      ("start", "bắt đầu", "I will start now.")],
     ("Câu hỏi Where / Is this...? đầu ca",
      "Where do I sit? hỏi chỗ. Is this my bundle? hỏi xác nhận.",
      ["Where do I sit today?", "Is this my bundle?", "I'm clocked in."]),
     ("Đọc số máy: machine EIGHT", "Nhấn số máy để không ngồi nhầm: eight ≠ eighty.",
      ["clock", "bundle", "seam", "eight"]),
     ["Báo với tổ trưởng là bạn đã chấm công và hỏi chỗ ngồi.",
      "Nhắc lại cỡ, màu và số lượng bó hàng vừa nhận."],
     [("What should the worker do first?", ["Start sewing", "Clock in", "Change the needle"], 1, "'Please clock in first.'"),
      ("Where should the worker sit?", ["Machine eight", "Machine eighteen", "The cutting room"], 0, "'Sit at machine eight.'"),
      ("What will the worker sew?", ["Collars", "Side seams", "Pockets"], 1, "'join the side seams'."),
      ("How many pieces are in the bundle?", ["Twelve", "Twenty", "Eight"], 1, "'twenty pieces'."),
      ("Choose the correct question.", ["Where I sit today?", "Where do I sit today?", "Where sit I today?"], 1, "Where + do + I + động từ?")]),

    ("A1", "Từ vựng", "Thay chỉ, suốt và kim",
     "Nói hết chỉ, suốt gần hết, kim cong và xin phép thay đúng cách.",
     "Worker: Excuse me. My thread is finished.\n"
     "Line leader: Change the top thread. Use white thread for this style.\n"
     "Worker: The bobbin is almost empty too.\n"
     "Line leader: Take a full bobbin from the box. Then sew two stitches to check.\n"
     "Worker: The needle looks bent. Should I change it?\n"
     "Line leader: Yes. Switch off the machine, change the needle, and call me if it still skips.",
     [("top thread", "chỉ trên", "Change the top thread."),
      ("bobbin", "suốt chỉ", "The bobbin is almost empty."),
      ("bent", "bị cong", "The needle looks bent."),
      ("switch off", "tắt máy", "Switch off the machine."),
      ("skip", "bỏ mũi", "Call me if it still skips."),
      ("style", "mã hàng, kiểu", "Use white thread for this style.")],
     ("Should I...? để xin ý kiến", "Should I + động từ: tôi có nên... không?",
      ["Should I change the needle?", "Should I use white thread?", "Should I call the mechanic?"]),
     ("Âm /θ/ và /ð/: thread, the bobbin", "thread: lưỡi giữa hai răng. Đừng đọc 'tờ-rét'.",
      ["thread", "bobbin", "needle", "switch"]),
     ["Báo hết chỉ và hỏi dùng màu chỉ nào.",
      "Nói kim bị cong và hỏi có nên thay không."],
     [("What is finished?", ["The bobbin only", "The thread", "The style"], 1, "'My thread is finished.'"),
      ("Which thread should the worker use?", ["Black thread", "White thread", "Navy thread"], 1, "'Use white thread'."),
      ("What should the worker take from the box?", ["A full bobbin", "A new bundle", "A ticket"], 0, "'Take a full bobbin'."),
      ("What is wrong with the needle?", ["It is missing", "It looks bent", "It is too long"], 1, "'The needle looks bent.'"),
      ("Choose the correct question.", ["Should I change the needle?", "Should I changing the needle?", "I should change needle?"], 0, "Should I + động từ nguyên mẫu.")]),

    ("A2", "Giao tiếp", "Đối chiếu bó cắt với phiếu",
     "Kiểm tra phiếu bó, cỡ, màu, số lượng và dừng may khi hàng không khớp.",
     "Worker: I got bundle number fourteen, but the ticket says size large.\n"
     "Line leader: Check the pieces. What size is on the fabric label?\n"
     "Worker: The label says medium. The colour is navy, not black.\n"
     "Line leader: Stop. Don't sew this bundle. Put it on the red table.\n"
     "Worker: There are also two pieces missing. I counted eighteen, not twenty.\n"
     "Line leader: Good catch. I'll ask the cutting room for the missing pieces and a correct ticket.",
     [("ticket", "phiếu bó", "The ticket says size large."),
      ("label", "nhãn", "The label says medium."),
      ("missing", "bị thiếu", "Two pieces are missing."),
      ("count", "đếm", "I counted eighteen."),
      ("cutting room", "tổ cắt", "I'll ask the cutting room."),
      ("catch", "phát hiện kịp", "Good catch.")],
     ("but / not để báo hàng không khớp", "Dùng but khi hai thông tin trái nhau; not để phủ định.",
      ["The ticket says large, but the label says medium.", "The colour is navy, not black.", "I counted eighteen, not twenty."]),
     ("Nhấn số khi đếm: eightTEEN, TWENty", "Nói rõ số lượng thiếu để tổ trưởng ghi đúng.",
      ["ticket", "label", "missing", "fourteen"]),
     ["Báo phiếu bó không khớp với nhãn trên hàng.",
      "Nói bạn đếm thiếu mấy chi tiết."],
     [("What size does the ticket say?", ["Medium", "Large", "Small"], 1, "'the ticket says size large'."),
      ("What size is on the fabric label?", ["Large", "Medium", "Small"], 1, "'The label says medium.'"),
      ("What should the worker do with this bundle?", ["Sew it quickly", "Not sew it", "Hide it"], 1, "'Don't sew this bundle.'"),
      ("How many pieces did the worker count?", ["Twenty", "Fourteen", "Eighteen"], 2, "'I counted eighteen'."),
      ("Choose the sentence that shows a mismatch.", ["The colour is navy, not black.", "The colour is navy and black.", "The colour navy black."], 0, "A, not B = là A, không phải B.")]),

    ("A2", "Kỹ năng", "Báo lỗi may ngay tại máy",
     "Mô tả nhăn đường may, bỏ mũi, vết dầu và hỏi cách xử lý.",
     "Worker: Can you look at this shirt? The seam is puckered, and I see skipped stitches on the hem.\n"
     "Line leader: When did it start?\n"
     "Worker: After I changed the needle. The first ten pieces look fine.\n"
     "Line leader: Unpick this one and resew it. Keep the bad pieces separate.\n"
     "Worker: There's also a small oil mark near the pocket.\n"
     "Line leader: Don't hide it. Mark it with a sticker and put it in the repair box.",
     [("puckered", "bị nhăn, bị dúm", "The seam is puckered."),
      ("skipped stitch", "mũi bỏ, mũi nhảy", "I see skipped stitches on the hem."),
      ("hem", "lai áo, gấu", "The hem is uneven."),
      ("unpick", "tháo đường may", "Unpick this one and resew it."),
      ("oil mark", "vết dầu", "There's an oil mark near the pocket."),
      ("repair box", "thùng hàng sửa", "Put it in the repair box.")],
     ("There's / I see để chỉ lỗi", "There's + danh từ; I see + lỗi trên sản phẩm.",
      ["There's an oil mark near the pocket.", "I see skipped stitches.", "The seam is puckered."]),
     ("Âm cuối: puckered, skipped, marked", "Đọc rõ -ed: skipped /skɪpt/, không nuốt âm cuối.",
      ["puckered", "skipped", "unpick", "repair"]),
     ["Chỉ cho tổ trưởng hai lỗi trên một chiếc áo.",
      "Hỏi phải để hàng lỗi ở đâu."],
     [("What is wrong with the seam?", ["It is puckered", "It is too short", "It is the wrong colour"], 0, "'The seam is puckered'."),
      ("Where are the skipped stitches?", ["On the collar", "On the hem", "On the sleeve"], 1, "'on the hem'."),
      ("When did the problem start?", ["This morning", "After the needle change", "After lunch only"], 1, "'After I changed the needle.'"),
      ("Where should the worker put the marked shirt?", ["In the finished box", "In the repair box", "On the red table only"], 1, "'put it in the repair box'."),
      ("Choose the correct sentence.", ["Don't hide it.", "Don't hiding it.", "Not hide it don't."], 0, "Don't + động từ nguyên mẫu.")]),

    ("A2", "Giao tiếp", "Máy kẹt, rối chỉ và mất điện",
     "Báo máy kẹt hoặc mất điện, dừng máy an toàn và hỏi máy dự phòng.",
     "Worker: My machine is jammed. The thread is tangled under the plate.\n"
     "Line leader: Stop sewing. Don't pull the fabric hard.\n"
     "Worker: I switched it off. Can the mechanic come?\n"
     "Line leader: Yes. Use the spare machine at the end of the line.\n"
     "Worker: The power just went off on two machines.\n"
     "Line leader: Wait. Don't touch the cables. I'll call the mechanic now.",
     [("jammed", "bị kẹt", "My machine is jammed."),
      ("tangled", "bị rối", "The thread is tangled."),
      ("plate", "mặt nguyệt, tấm kim", "The thread is under the plate."),
      ("spare", "dự phòng", "Use the spare machine."),
      ("power", "điện", "The power went off."),
      ("cable", "dây điện", "Don't touch the cables.")],
     ("Câu mệnh lệnh phủ định: Don't + V", "Don't pull / Don't touch: cấm làm việc nguy hiểm.",
      ["Don't pull the fabric hard.", "Don't touch the cables.", "Stop sewing."]),
     ("Nối âm: switched it off /swɪtʃt‿ɪt‿ɒf/", "Nói liền 'switched it off' khi báo đã tắt máy.",
      ["jammed", "tangled", "spare", "cable"]),
     ["Báo máy kẹt và hỏi thợ máy.",
      "Nhắc đồng nghiệp không kéo vải mạnh và không chạm dây điện."],
     [("What is tangled under the plate?", ["The fabric", "The thread", "A cable"], 1, "'The thread is tangled under the plate.'"),
      ("What must the worker not do?", ["Switch off the machine", "Pull the fabric hard", "Call the line leader"], 1, "'Don't pull the fabric hard.'"),
      ("Which machine should the worker use?", ["Machine eight", "The spare machine", "The cutting machine"], 1, "'Use the spare machine'."),
      ("What happened to two machines?", ["They ran out of thread", "The power went off", "They were moved"], 1, "'The power just went off'."),
      ("Choose the safety instruction.", ["Don't touch the cables.", "Don't touching cables.", "Not touch the cables."], 0, "Don't + động từ nguyên mẫu.")]),

    ("B1", "Kỹ năng", "Đọc phiếu hướng dẫn may",
     "Đọc đường may, dấu khớp rập, mật độ mũi và may thử một sản phẩm trước.",
     "Line leader: Before you start, read the work instruction for this style.\n"
     "Worker: It says seam allowance is one centimetre, and I must match the notches.\n"
     "Line leader: Right. Sew twelve stitches per inch. Topstitch the pocket with the same thread colour.\n"
     "Worker: What if the notch is hard to see?\n"
     "Line leader: Stop and ask. Don't guess. A wrong seam allowance will fail the measurement check.\n"
     "Worker: Okay. I'll sew one piece first and show you.\n"
     "Line leader: Good. Only continue when the first piece matches the sample.",
     [("work instruction", "phiếu hướng dẫn may", "Read the work instruction."),
      ("seam allowance", "đường may, cử may", "The seam allowance is one centimetre."),
      ("notch", "dấu bấm, dấu khớp rập", "Match the notches."),
      ("stitches per inch", "số mũi trên một inch", "Sew twelve stitches per inch."),
      ("topstitch", "may diễu", "Topstitch the pocket."),
      ("guess", "đoán", "Don't guess.")],
     ("must / Don't / What if...?", "must = bắt buộc; Don't guess; What if...? = nếu ... thì sao?",
      ["I must match the notches.", "Don't guess.", "What if the notch is hard to see?"]),
     ("Đọc thông số: twelve stitches per inch", "Nhấn số và đơn vị: TWELVE stitches per INCH.",
      ["allowance", "notch", "topstitch", "instruction"]),
     ["Đọc to cử may và mật độ mũi trên phiếu.",
      "Hỏi tổ trưởng khi không thấy dấu bấm."],
     [("What is the seam allowance?", ["One centimetre", "Twelve centimetres", "One inch"], 0, "'seam allowance is one centimetre'."),
      ("How many stitches per inch?", ["Ten", "Twelve", "Twenty"], 1, "'twelve stitches per inch'."),
      ("What should the worker do if the notch is hard to see?", ["Guess", "Stop and ask", "Skip that piece"], 1, "'Stop and ask. Don't guess.'"),
      ("When can the worker continue?", ["After sewing twenty pieces", "When the first piece matches the sample", "After lunch"], 1, "'when the first piece matches the sample'."),
      ("Choose the correct sentence.", ["I must match the notches.", "I must matching the notches.", "I must to match the notches."], 0, "must + động từ nguyên mẫu.")]),

    ("B1", "Giao tiếp", "Cắt chỉ và chuyển sang công đoạn sau",
     "Báo đã xong bó, xác nhận đã cắt chỉ, đếm hàng và giao đúng vị trí.",
     "Worker: I've finished this bundle. All twenty hems are sewn.\n"
     "Next operator: Are the threads trimmed?\n"
     "Worker: Yes. I trimmed the loose threads and counted the pieces twice.\n"
     "Next operator: Please put the bundle ticket on top and place it on my left.\n"
     "Worker: Here it is. Two pieces need pressing because the seam is a bit open.\n"
     "Next operator: Thanks. I'll press those two before I attach the labels.",
     [("trim", "cắt chỉ thừa", "Are the threads trimmed?"),
      ("loose thread", "chỉ thừa, chỉ sổ", "I trimmed the loose threads."),
      ("twice", "hai lần", "I counted the pieces twice."),
      ("press", "ủi, là", "Two pieces need pressing."),
      ("open seam", "đường may hở", "The seam is a bit open."),
      ("attach", "gắn, đính", "I'll attach the labels.")],
     ("Hiện tại hoàn thành khi giao việc: I've finished",
      "I've finished = đã làm xong tính đến lúc giao hàng.",
      ["I've finished this bundle.", "I've trimmed the threads.", "Have you counted the pieces?"]),
     ("Âm /tʃ/ cuối: attach, stitch", "attach: đọc rõ 'ch' cuối, không thành 'a-tát'.",
      ["trim", "twice", "press", "attach"]),
     ["Báo đồng nghiệp công đoạn sau là bạn đã xong bó.",
      "Nói hai sản phẩm cần ủi vì đường may hơi hở."],
     [("How many hems are sewn?", ["Ten", "Twenty", "Two"], 1, "'All twenty hems are sewn.'"),
      ("How many times did the worker count?", ["Once", "Twice", "Three times"], 1, "'counted the pieces twice'."),
      ("Where should the bundle go?", ["On the right", "On the left", "In the repair box"], 1, "'place it on my left'."),
      ("Why do two pieces need pressing?", ["The seam is a bit open", "The colour is wrong", "The labels are missing"], 0, "'the seam is a bit open'."),
      ("Choose the present perfect.", ["I finished this bundle yesterday now.", "I've finished this bundle.", "I finishing this bundle."], 1, "I've + V3.")]),

    ("B1", "Từ vựng", "Kim gãy: dừng máy và tìm đủ mảnh",
     "Báo kim gãy, tìm đủ mảnh kim và không để mảnh kim lọt vào sản phẩm.",
     "Worker: I broke a needle. I stopped the machine at once.\n"
     "Line leader: Did you find every piece of the broken needle?\n"
     "Worker: I found the tip and the shank. One small piece is still missing.\n"
     "Line leader: Don't sew again. Search the fabric, the floor and the machine. We must find all pieces.\n"
     "Worker: I found it under the presser foot. Here are all the pieces on the magnet.\n"
     "Line leader: Good. Put them in the needle box and write the time. A missing needle piece must never go into a garment.",
     [("broken needle", "kim gãy", "I broke a needle."),
      ("tip", "đầu kim", "I found the tip."),
      ("shank", "chuôi kim", "I found the shank."),
      ("presser foot", "chân vịt", "It was under the presser foot."),
      ("magnet", "nam châm", "The pieces are on the magnet."),
      ("needle box", "hộp kim gãy", "Put them in the needle box.")],
     ("must never / at once", "must never = tuyệt đối không; at once = ngay lập tức.",
      ["I stopped the machine at once.", "A needle piece must never go into a garment.", "Don't sew again."]),
     ("Trọng âm: PRESser foot, MAG-net, NEEDLE box", "Nhấn âm đầu các cụm dụng cụ.",
      ["needle", "presser", "magnet", "shank"]),
     ["Báo kim gãy và nói bạn đã dừng máy ngay.",
      "Nói còn thiếu một mảnh kim và bạn sẽ tìm tiếp."],
     [("What did the worker do at once?", ["Sewed faster", "Stopped the machine", "Changed the bundle"], 1, "'I stopped the machine at once.'"),
      ("What is still missing at first?", ["The tip", "The shank", "One small piece"], 2, "'One small piece is still missing.'"),
      ("Where was the last piece found?", ["On the floor", "Under the presser foot", "In the repair box"], 1, "'under the presser foot'."),
      ("Where should the broken pieces go?", ["In the trash on the floor", "In the needle box", "Back on the machine"], 1, "'Put them in the needle box'."),
      ("Choose the rule.", ["A needle piece must never go into a garment.", "A needle piece must never going into a garment.", "Never a needle piece go."], 0, "must never + động từ nguyên mẫu.")]),

    ("B2", "Giao tiếp", "Đề nghị tháo may và làm lại trên chuyền",
     "So với mẫu đã duyệt, nêu số lượng ảnh hưởng và đề xuất sửa trong ca.",
     "Worker: I think we should unpick these collars. The points don't match the sample, even though the stitch looks straight.\n"
     "Line leader: How many pieces are affected?\n"
     "Worker: About thirty. I noticed it when I compared the third bundle with the approved sample.\n"
     "Line leader: If we ship them like this, the line will have to stop later.\n"
     "Worker: If we unpick now, we lose about an hour, but we can resew them before the end of the shift.\n"
     "Line leader: Do that. Keep the repaired pieces separate and ask QC to check the first five.\n"
     "Worker: I'll start with the worst collars and report when the first five are ready.",
     [("collar point", "đỉnh cổ áo", "The points don't match the sample."),
      ("affected", "bị ảnh hưởng", "How many pieces are affected?"),
      ("approved sample", "mẫu đã duyệt", "I compared it with the approved sample."),
      ("resew", "may lại", "We can resew them before the end of the shift."),
      ("shift", "ca làm", "before the end of the shift"),
      ("repaired", "đã sửa", "Keep the repaired pieces separate.")],
     ("If + hiện tại, will / can: nêu hệ quả trên chuyền",
      "If we unpick now, we can resew... — điều kiện có thật, dùng để đề xuất.",
      ["If we unpick now, we can resew them today.", "If we ship them like this, the line will stop later.", "I'll report when the first five are ready."]),
     ("Ngữ điệu đề xuất: I THINK we should unPICK",
      "Nói chậm, nhấn đề xuất, không đổ lỗi cho người khác.",
      ["unpick", "affected", "approved", "resew"]),
     ["Đề nghị tháo may vì cổ áo không khớp mẫu.",
      "Nói bạn sẽ báo khi năm sản phẩm sửa đầu tiên sẵn sàng."],
     [("What does not match the sample?", ["The collar points", "The thread colour only", "The size labels"], 0, "'The points don't match the sample'."),
      ("How many pieces are affected?", ["Five", "About thirty", "Three"], 1, "'About thirty'."),
      ("When did the worker notice the problem?", ["At clock-in", "When comparing the third bundle with the sample", "After shipping"], 1, "'when I compared the third bundle'."),
      ("What should happen to the first five repaired pieces?", ["They go straight to packing", "QC should check them", "They go in the trash"], 1, "'ask QC to check the first five'."),
      ("Choose the first conditional.", ["If we unpick now, we can resew them.", "If we unpicked now, we can resew.", "If we unpick now, we could resewed."], 0, "If + hiện tại, can/will + V.")]),

    ("B2", "Kỹ năng", "Bàn giao cuối ca",
     "Báo sản lượng, hàng còn lại, sự cố máy và ghi chú cho ca sau.",
     "Worker: Before I leave, here's my end-of-shift report.\n"
     "Line leader: Go ahead.\n"
     "Worker: I finished one hundred and eighty pieces. Twenty pieces are still in the bundle, waiting for thread.\n"
     "Line leader: Any machine problems or quality issues?\n"
     "Worker: Machine eight skipped stitches after three o'clock. The mechanic adjusted the tension, and the last forty pieces are fine. I left two stained pieces in the repair box.\n"
     "Line leader: Thanks. Please tell the next shift that the navy thread is low, and don't start a new bundle if the bobbin is almost empty.\n"
     "Worker: I'll write that on the handover sheet and clean my table before I clock out.",
     [("end of shift", "cuối ca", "Here's my end-of-shift report."),
      ("tension", "sức căng chỉ", "The mechanic adjusted the tension."),
      ("stained", "bị bẩn", "I left two stained pieces in the repair box."),
      ("handover sheet", "phiếu bàn giao", "I'll write that on the handover sheet."),
      ("clock out", "chấm công ra ca", "Clean my table before I clock out."),
      ("low", "sắp hết", "The navy thread is low.")],
     ("Quá khứ đơn để bàn giao việc đã xảy ra trong ca",
      "I finished / The mechanic adjusted: việc đã xong trong ca vừa rồi.",
      ["I finished one hundred and eighty pieces.", "The mechanic adjusted the tension.", "I left two stained pieces in the repair box."]),
     ("Báo cáo: nói số trước, sự cố sau",
      "ONE hundred and EIGHty pieces. Sau đó mới nói máy và hàng sửa.",
      ["tension", "handover", "stained", "shift"]),
     ["Báo cáo cuối ca: số đã làm và số còn lại.",
      "Ghi một lưu ý cho ca sau về chỉ hoặc suốt."],
     [("How many pieces did the worker finish?", ["80", "180", "40"], 1, "'one hundred and eighty pieces'."),
      ("Why are twenty pieces still in the bundle?", ["They are waiting for thread", "The power is off", "QC rejected them"], 0, "'waiting for thread'."),
      ("What did the mechanic adjust?", ["The needle box", "The tension", "The bundle ticket"], 1, "'adjusted the tension'."),
      ("What should the next shift know?", ["The navy thread is low", "The factory is closed", "All bobbins are full"], 0, "'the navy thread is low'."),
      ("Choose the past-tense report.", ["I finish 180 pieces.", "I finished 180 pieces.", "I finishing 180 pieces."], 1, "Báo việc đã xong trong ca: V2.")]),
]
