# MỤC LỤC CẨM NĂNG KIẾN TRÚC DỮ LIỆU AMOS VAECO

- [MỘT SỐ PROGRAM/ TÍNH NĂNG HỖ TRỢ VIỆC TÌM HIỂU BẢNG DỮ LIỆU](#một-số-program-tính-năng-hỗ-trợ-việc-tìm-hiểu-bảng-dữ-liệu)
  - [LẤY ID CỦA BẢN TIN TRONG BẢNG DỮ LIỆU QUA UI (AMOS)](#lấy-id-của-bản-tin-trong-bảng-dữ-liệu-qua-ui-amos)
    - [Khái niệm](#khái-niệm)
    - [Lựa chọn thông tin cần lấy ID](#lựa-chọn-thông-tin-cần-lấy-id)
  - [GHI LOG ĐỂ XEM CÁC CÂU LỆNH SQL MÀ AMOS SỬ DỤNG](#ghi-log-để-xem-các-câu-lệnh-sql-mà-amos-sử-dụng)
    - [Nguyên lý](#nguyên-lý)
- [YÊU CẦU BẢO DƯỠNG](#yêu-cầu-bảo-dưỡng)
    - [Khái niệm](#khái-niệm)
  - [REQUIREMENT](#requirement)
    - [TASK VÀ TASKCARD](#task-và-taskcard)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [Tính tương ứng của task (task item) và taskcard ở các bảng dữ liệu](#tính-tương-ứng-của-task-task-item-và-taskcard-ở-các-bảng-dữ-liệu)
    - [Một số ví dụ câu lệnh SQL](#một-số-ví-dụ-câu-lệnh-sql)
    - [CHECK TYPE VÀ INTERNAL CHECK](#check-type-và-internal-check)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
  - [EFFECTIVITY LINK AND EFFECTIVITY](#effectivity-link-and-effectivity)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [Status trong các bảng liên quan đến Effectivity](#status-trong-các-bảng-liên-quan-đến-effectivity)
    - [Effectivity revision](#effectivity-revision)
    - [Effectivity rule](#effectivity-rule)
    - [Effectivity của những OMP taskcard được tạo ra từ MMP task](#effectivity-của-những-omp-taskcard-được-tạo-ra-từ-mmp-task)
    - [SQL](#sql)
  - [WORK TEMPLATE](#work-template)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [requirement_header/ event_effectivity_link](#requirement_header-event_effectivity_link)
    - [SQL](#sql)
    - [WORKTEMPLATE DETAIL](#worktemplate-detail)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
    - [WORK STEP REPOSITORY](#work-step-repository)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
  - [TIME REQUIREMENT](#time-requirement)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [requirement_header/ event_effectivity_link](#requirement_header-event_effectivity_link)
    - [SQL](#sql)
  - [REQUIREMENT LINK](#requirement-link)
    - [SQL](#sql)
  - [EVENT HEADER](#event-header)
    - [SQL](#sql)
  - [EVENT](#event)
    - [SQL](#sql)
    - [Một số ví dụ](#một-số-ví-dụ)
    - [SQL](#sql)
    - [SQL](#sql)
  - [WORK ORDER](#work-order)
    - [SQL](#sql)
    - [EVENT VÀ SOURCE W/T (W/T mà EVENT được tạo ra)](#event-và-source-wt-wt-mà-event-được-tạo-ra)
    - [SQL](#sql)
    - [WORKORDER CHO WORK TEMPLATE](#workorder-cho-work-template)
    - [WORKORDER CHO EVENT VÀ NON TECHNICAL TASK](#workorder-cho-event-và-non-technical-task)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
    - [TASK - TASKCARD - EVENT -WO](#task---taskcard---event--wo)
- [CHƯƠNG TRÌNH BẢO DƯỠNG](#chương-trình-bảo-dưỡng)
  - [MASTER MAINTENANCE PROGRAM](#master-maintenance-program)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
  - [OPERATOR MAINTENANCE PROGRAM](#operator-maintenance-program)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [JOBCARD vs WORKTEMPLATE REVISION OF REQUIREMENT/ CR](#jobcard-vs-worktemplate-revision-of-requirement-cr)
    - [SQL](#sql)
- [CONFIGURATION](#configuration)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
    - [CONFIGURATION AND ROTABLE](#configuration-and-rotable)
- [COUNTER](#counter)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [ROTABLES](#rotables)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [SOFTWARE](#software)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [PART REPLACEMENT EVENT](#part-replacement-event)
    - [SQL](#sql)
- [WORK PACKAGE](#work-package)
    - [Khái niệm](#khái-niệm)
    - [Các bảng dữ liệu chủ yếu](#các-bảng-dữ-liệu-chủ-yếu)
    - [wp_header](#wp_header)
    - [wp_assignment](#wp_assignment)
    - [wp_content](#wp_content)
    - [wp_history](#wp_history)
    - [wo_event_chain](#wo_event_chain)
    - [event_finding](#event_finding)
    - [SQL](#sql)
- [FLIGHT LEG AND LOG](#flight-leg-and-log)
    - [Khái niệm](#khái-niệm)
    - [Các bảng dữ liệu chủ yếu](#các-bảng-dữ-liệu-chủ-yếu)
    - [fl2_header](#fl2_header)
    - [fl2_leg](#fl2_leg)
    - [ac_utilization](#ac_utilization)
    - [leg_additional](#leg_additional)
    - [fl2_xxxxx](#fl2_xxxxx)
    - [fl2_xxxxx](#fl2_xxxxx)
    - [fl2_etlb](#fl2_etlb)
    - [SQL](#sql)
- [DEFERRED DEFECT](#deferred-defect)
    - [SQL](#sql)
- [DOCUMENT SIGN-OFF TREE](#document-sign-off-tree)
    - [SQL](#sql)
- [ORDER AND RECEIVING](#order-and-receiving)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [PICKSLIP AND PICKING LIST](#pickslip-and-picking-list)
    - [Khái niệm](#khái-niệm)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [RESOURCES](#resources)
    - [SQL](#sql)
- [APPROVAL CONTROL](#approval-control)
    - [Giải thích](#giải-thích)
    - [SQL](#sql)
- [HISTORY OF EVENTS/ TRANSACTIONS/ RECORDS](#history-of-events-transactions-records)
    - [SQL](#sql)
- [LOGIN SIGN vs USER SIGN](#login-sign-vs-user-sign)
    - [SQL](#sql)
- [SIGNING EVENT](#signing-event)

---


# MỘT SỐ PROGRAM/ TÍNH NĂNG HỖ TRỢ VIỆC TÌM HIỂU BẢNG DỮ LIỆU

## LẤY ID CỦA BẢN TIN TRONG BẢNG DỮ LIỆU QUA UI (AMOS)

### Khái niệm

Mỗi bản tin (record) trong bảng dữ liệu của AMOS thường có một ID (duy nhất và vì thế cũng là Key) và thường là dữ liệu số. Các liên kết giữa các bảng đều thông qua các ID này.

Các ID thường có tên dạng xxxxxno_i như mpno_i, flightlogno_i, event_perfno_i

Người dùng có thể lấy ID của một số bản tin thông qua UI (AMOS) theo các bước sau đây

Các bước thực hiện

### Lựa chọn thông tin cần lấy ID

(1)	Nhấn chuột phải, menu chọn nhanh hiện ra, chọn đối tượng liên quan, chọn vào Copy Link. AMOS sẽ copy một số thông tin vào clipboard

Trong ví dụ trên thì thông tin người dùng tương tác là Effectivity Link

(2)	Mở một trình soạn thảo (Notepad, MS word) rồi Paste dữ liệu từ clipboard ra và xem

Một số dạng cơ bản gồm:

| Effectivity link | amos://EFL.49230 | event_effectivity_link. effectivity_linkno_i = 49230 |

| --- | --- | --- |

| Time requirement revision | amos://TR.19903&:=;Active in use | treq_time_requirement. timerequirementno_i = 19903 |

| Document | amos://DO.18096&:=;EO-2017-2114/EO*  (Rev.: 05 Issued by: BOEIN) | doc_header.docno_i = 18096 |

## GHI LOG ĐỂ XEM CÁC CÂU LỆNH SQL MÀ AMOS SỬ DỤNG

### Nguyên lý

AMO cung cấp APN 8 để xem các log của ứng dụng, trong đó cung cấp người dùng có thể quan sát các câu lệnh SQL mà ứng dụng sử dụng để lấy dữ liệu và hiện thị trên UI (AMOS).

Thông thường để tìm kiếm các bảng dữ liệu liên quan thì người dùng tạo ra các đối tượng có các trường dữ liệu không giống nhau rồi đọc log thì sẽ biết dữ liệu được INSERT hoặc UPDATE hoặc DELETE ở bảng nào.

# YÊU CẦU BẢO DƯỠNG

### Khái niệm

Maintenance Requirement là định nghĩa yêu cầu cần thực hiện

Effectivity là điều kiện chọn lọc Máy bay/ thiết bị cần thực hiện yêu cầu

Work template: Cách thức để thực hiện yêu cầu

Time Requirement: Thời điểm phải thực hiện yêu cầu

Event Header: Tổ hợp Yêu cầu + đối tượng phải thực hiện yêu cầu. Tại phase này AMOS đưa thêm một loại Event mới đó là Part Replacement được tạo ra từ Document và Part Requirement loại Off-wing.

Event: Đối tượng để quản lý việc thực hiện yêu cầu bao gồm lần thực hiện đã xong, lần thực hiện tiếp theo và lần thực hiện trong tương lai (sau lần thực hiện tiếp theo)

## REQUIREMENT

### TASK VÀ TASKCARD

### Khái niệm

Taskcard generate từ MMP lẫn Operator specific task card đều có Task revision. Với Task card generate từ MMP thì Task revision nằm trong MMP revision trong khi với Operator specific taskcard thì Task revision nằm trong OMP revision.

### Giải thích

Đường liền là đường đầy đủ theo process qua Application (UI). Đường đứt là đường nối nhanh để lấy dữ liệu

msc_taskcard: Task. Do một task cũng chỉ có 1 item nên có thể xem msc_taskcard lẫn msc_item_header đều thể hiện task.

msc_taskcard_version: Task revision. Do task revision cũng chỉ có 1 item nên có thể xem msc_taskcard_version lẫn msc_item đều thể hiện task revision

msc_req_link_header.req_link_headerno_i: taskcard header. Một taskcard header sẽ đại diện cho một hoặc nhiều taskcard revision trong một OMP.  msc_req_link_header.title chỉ lưu taskcard identifier của revision cuối cùng của taskcard. msc_req_link_header (TCREQLIH) là root của msc_requirement_tc_link (TCREQLI).

msc_requirement_tc_link: taskcard revision.

msc_item.itemno_i thường được xem là primary key của task revision chứ không phải msc_taskcard_version.taskcard_verno_i. Nói chung msc_item.itemno_i dùng để kết nối task revision với W/T, T/REQ và Event.

Mỗi task có một item nên số bản tin của msc_taskcard và msc_item_header là bằng nhau. Cũng vì lý do này mà số bản tin của msc_item và msc_taskcard_version là bằng nhau.

msc_item.title chứa ITEM của Task revision trong khi msc_item_header.title là ITEM của revision cuối cùng của task

msc_requirement_tc_link.req_linkno_i : primary key của taskcard revision. Dùng để kết nối với W/T, T/REQ và Event.

Định danh một task revision là tổ hợp

| Thông số | Dữ liệu |

| --- | --- |

| MP | msc_maitenance_program.mpno |

| task number | msc_taskcard.taskcardno |

| task revision number | msc_taskcard_version.revision_no |

Định danh của taskcard revision là tổ hợp:

| Thông số | Dữ liệu |

| --- | --- |

| OMP | msc_maitenance_program.mpno |

| taskcard number | msc_requirement_tc_link.taskcardno |

| taskcard identifier | msc_req_link_header.title |

| taskcard revision number | msc_requirement_tc_link.revision_no |

| MP | msc_maitenance_program.mpno |

| task number | msc_taskcard.taskcardno |

| task revision number | msc_taskcard_version.revision_no |

Taskcard revision được tạo ra ở một trong các trường hợp như sau:

Tạo OMP mới (có thể xem như tạo revision đầu tiên cho một OMP mới) từ một MMP revision trong APN 249. Trong trường hợp này taskcard header cũng được tạo ra, taskcard revision được tạo ra là revision đầu tiên.

Tạo taskcard từ Existing task trong APN 1934. Trong trường hợp này taskcard header cũng được tạo ra, taskcard revision được tạo ra là revision đầu tiên.

Revise một taskcard revision để tạo taskcard revision mới. Trường hợp này taskcard header sẽ giữ nguyên như đã tạo trước đó nhưng taskcard number/ taskcard identifier/ taskcard revision number sẽ thay đổi còn task revision sẽ giữ nguyên.

Tạo OMP revision từ một OMP revision đang active và base on một MMP revision có task revision mới so với MMP revision đã base on trước đó. Trường hợp này taskcard header sẽ giữ nguyên như đã tạo trước đó, taskcard revision number không đổi nhưng task revision number thay đổi.

### Tính tương ứng của task (task item) và taskcard ở các bảng dữ liệu

|  | Task (Task item) | Taskcard | Ghi chú |

| --- | --- | --- | --- |

| Header | msc_taskcard và msc_item_header | msc_req_link_header | Task: Chỉ lưu giữ ITEM của Task Revision cuối cùng<br>Taskcard: Chỉ lưu giữ taskcard identifier của taskcard revision |

| Revision | msc_taskcard_version và msc_item | msc_requirement_tc_link |  |

### Một số ví dụ câu lệnh SQL

Theo liên kết đầy đủ

``sql
SELECT tsk.taskcardno_i AS task_uid, tsk.taskcardno AS task_number, tsk.title task_title,
`

ihd.item_headerno_i, ihd.title, ti.itemno_i, ti.item_title,

tsr.taskcard_verno_i  AS task_rev_uid, tsr.revision_no AS task_rev_no,

rlh.req_link_headerno_i taskcard_header_uid, rtl.req_linkno_i AS taskcard_rev_uid ,

rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no, omp.mpno

FROM msc_taskcard tsk

JOIN msc_item_header ihd ON tsk.taskcardno_i = ihd.taskcardno_i

JOIN msc_item ti ON ihd.item_headerno_i = ti.item_headerno_i

JOIN msc_taskcard_version tsr ON ti.taskcard_verno_i = tsr.taskcard_verno_i

JOIN msc_requirement_tc_link rtl ON tsr.taskcard_verno_i = rtl.taskcard_verno_i_mri

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

JOIN msc_maintenance_program omp ON rtl.mpno_i_operator = omp.mpno_i

WHERE tsk.taskcardno = '200141-01-1'

Theo liên kết taskcard header

``sql
SELECT tsk.taskcardno_i AS task_uid, tsk.taskcardno AS task_number, tsk.title task_title,
`

ihd.item_headerno_i, ihd.title, rtl.taskcard_verno_i_mri  task_rev_uid,

rlh.req_link_headerno_i taskcard_header_uid, rtl.req_linkno_i AS taskcard_rev_uid ,

rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no, omp.mpno

FROM msc_taskcard tsk

JOIN msc_item_header ihd ON tsk.taskcardno_i = ihd.taskcardno_i

JOIN msc_req_link_header rlh ON ihd.item_headerno_i = rlh.item_headerno_i

JOIN msc_requirement_tc_link rtl ON rlh.req_link_headerno_i = rtl.req_link_headerno_i

JOIN msc_maintenance_program omp ON rtl.mpno_i_operator = omp.mpno_i

WHERE tsk.taskcardno =  '200141-01-1'

Theo liên kết rút gọn

``sql
SELECT tsk.taskcardno_i AS taskno_uid, tsk.taskcardno AS task_number, tsk.title task_title,
`

tsr.taskcard_verno_i AS task_rev_uid, tsr.revision_no AS task_rev_no,

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no

FROM msc_taskcard tsk

JOIN msc_taskcard_version tsr ON tsk.taskcardno_i = tsr.taskcardno_i

JOIN msc_requirement_tc_link rtl ON tsr.taskcard_verno_i = rtl.taskcard_verno_i_mri

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

WHERE tsk.taskcardno = '200231-03-1'

### CHECK TYPE VÀ INTERNAL CHECK

### Khái niệm

Check type có thể có một hoặc nhiều internal check. Nếu check type có MỘT internal check thì Internal Check duy nhất có tên trùng với Check Type. Nếu check type có NHIỀU internal check thì tên các internal check sẽ ghép với số thứ tự của các internal check như 1,2,…Ví dụ A check có 4 internal check thì các Internal Check là A01, A02, A03 và A04.

### Giải thích

check_type.checkno_i là primary key của Check Type (CHT)

check_type_int.check_intno_i là primary key của Internal Check (CHTI)

check_type là root của check_type_int

### SQL

``sql
SELECT cht.check_type AS checktype, ich.internal_check AS intcheck
`

FROM check_type cht

JOIN check_type_int ich ON cht.checkno_i = ich.checkno_i

ORDER BY checktype, intcheck

## EFFECTIVITY LINK AND EFFECTIVITY

### Khái niệm

Effectivity được xem như một bộ lọc để xác định máy bay/ thiết bị phải đáp ứng Maintenance Requirement cũng như áp dụng MEL, Function Position,…Tuy nhiên cần phân biệt Effectivity và Effectivity Link. W/T và T/REQ có 2 level là Requirement Level và Effectivity Level thì W/T và T/REQ  Effectivity level không phải gắn với Effectivity là gắn với Effectivity Link.

Taskcard và Internal check thừa hưởng Effectivity từ Task item và Check type chứ không duy trì Effectivity độc lập.

### Giải thích

event_effectivity_mapping chỉ áp dụng cho Document để tìm LAST DONE – NEXT DUE của Document

event_effectivity_link là hub để kết nối giữa các Requirement, MEL item, FP,… với Effectivity  và vì thế tạo ra các Effectivity link như sau

| Requirement/ MEL item/  FP,… | event_type  (XXXX) | event_key = Primary key of requirement/ MEL item/ FP (YYYY) | Note |

| --- | --- | --- | --- |

| Check Type | CHT | check_type.checkno_i |  |

| Internal Check | CHTI | check_type_int.check_intno_i |  |

| Document | DO | doc_header.docno_i |  |

| Part requirement | PARTREQ | part_requirement.part_requirementno_i |  |

| Task item revision | TI | msc_item.itemno_i |  |

| Taskcard revision | TCREQLI | msc_requirement_tc_link.req_linkno_i |  |

| Configuration | ACCONF | conf_config.conf_configno_i |  |

| Function Position | ACLOCID | conf_fp.conf_fpno_i |  |

| MEL/ CDL/ NEF item | MI | mel_item. mel_itemno_i |  |

| Publication Document | PMDOCU | pm_publication. pm_publicationno_i |  |

### Status trong các bảng liên quan đến Effectivity

event_effectivity_link.status: is used to check whether the entry belongs to an archived or an active maintenance requirement 0: active, 9: inactive (archived)

event_effectivity.status: 0: acive, 1: inactive, 2: new, 3: ?????

### Effectivity revision

event_effectivity thực chất là chứa một effectivity revision. Trong event_effectivity_link, một Effectivity link sẽ chỉ có duy nhất môt effectivity revision. Điều này là khác với cách quản lý revision ở W/T, T/REQ.

event_effectivity. revision_effectivityno_i chứa revision tiếp theo nên muốn tìm các effectivity revision khác nhau của một effectivity link chỉ còn cách dựa theo tham số này (lần ngược theo chuỗi) chứ không thể dựa vào event_effectivity_link.

### Effectivity rule

Effectivity revision (event_effectivity) liên kết với rule (là các rule phức tạp được tạo bằng cách lắp ghép các  jigsaw puzzle) qua xml_rule_content.event_key và xml_rule_content.event_type cùng với các bảng xml_rule_set_elt và xml_rule. Dữ liệu này là cực ít lấy ra vì nó không ở dạng tường minh, chỉ sử dụng qua UI.

### Effectivity của những OMP taskcard được tạo ra từ MMP task

Các taskcard được tạo từ MMP task revision sẽ không có effectivity riêng mà thừa hưởng từ effectivity của MMP task revision tương ứng. Tuy trên AMOS chỉ hiện các Effectivity thỏa mãn tham số về Operator nhưng trong cơ sở dữ liệu, taskcard sẽ bảo gồm tất cả effectivity của MMP task. Vì vậy khi lấy eff cho taskcard phải xét đến tham số Operator của OMP.

### SQL

Đối với Taskcard

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp, op.operated_by,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no,

eel.effectivity_linkno_i, eff.title eff_title, eff.effectivityno_i,  adr.vendor eff_operator

FROM msc_maintenance_program op

JOIN msc_mp_link mml ON  op.mpno_i = mml.mpno_i_operator

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

JOIN event_effectivity_link eel ON rtl.req_linkno_i = eel.event_key AND eel.event_type = 'TCREQLI'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i AND eff.status = 0

``sql
LEFT JOIN event_effectivity_rules erl ON eff.effectivityno_i = erl. effectivityno_i
`

``sql
LEFT JOIN address adr ON erl.aircraft_operator = adr.address_i
`

``sql
WHERE op.mpno = 'HVN-A320/A321' AND opr.revision_no = '23/00' AND
`

((adr.vendor IS NULL) OR (op.operated_by  = adr.vendor))

ORDER BY taskcard_number, taskcard_identifier

Đối với Configuration

SELECT cf.name,

eel.effectivity_linkno_i, eff.effectivityno_i, eff.revision_effectivityno_i as next_eff_rev, eff.status, eff.title

FROM conf_config cf

JOIN event_effectivity_link eel ON cf.conf_configno_i = eel.event_key AND eel.event_type = 'ACCONF'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i AND eff.status = 0

``sql
LEFT JOIN event_effectivity_rules erl ON eff.effectivityno_i = erl. effectivityno_i
`

``sql
LEFT JOIN event_effectivity_sns esn ON eff.effectivityno_i = esn. effectivityno_i
`

WHERE cf.name = 'B787'

Đối với Function Position

SELECT cf.name, fph.code,

eel.effectivity_linkno_i, eff.effectivityno_i, eff.revision_effectivityno_i as next_eff_rev, eff.status, eff.title

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

JOIN conf_fp fp ON fph.conf_fp_headerno_i = fp.conf_fp_headerno_i

JOIN event_effectivity_link eel ON fp.conf_fpno_i = eel.event_key AND eel.event_type = 'ACLOCID'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i  AND eff.status = 0

``sql
LEFT JOIN event_effectivity_rules erl ON eff.effectivityno_i = erl. effectivityno_i
`

``sql
LEFT JOIN event_effectivity_sns esn ON eff.effectivityno_i = esn. effectivityno_i
`

WHERE cf.name  = 'B787'

Đối với taskcard

## WORK TEMPLATE

### Khái niệm

W/T thường có 2 level. Level cho chính Maintenance Requirement, Level cho Effectivity Link của Maintenance Requirement.

### Giải thích

worktemplate_link là hub để liên kết W/T với Maintenance Requirement, Effectivity Link và Part Removal Effectivity tương ứng với worktemplate_link.event_type là REQH, EFL và PARE

wo_header.event_perfno_i < 0 and wo_header.type = 'T'. Thành phần chi tiết của W/T lấy theo wo_header (xem ở phần tiếp)

In case of a Work Template the type is saved after the creation, event_type of wo_header:

'TW' ='Standalone Work Template'

'JC' ='Jobcard'

'JP' ='Jobcard Panel'

'CD' ='Customer Requirement - Document'

'CC' ='Customer Requirement - Check'

'CT' ='Customer Requirement - Task'

'CP' ='Customer Requirement - Part'

'SH' ='Shopcard'

'CO' ='Customer Requirement Component'

Một số W/T không link với worktemplate_link do đây là các W/T dạng non-managed cho Job card, Customer requirement, Shop card,…

Maintenance Requirement không link trực tiếp với worktemplate_link mà thông qua requirement_header.

Part Removal Effectivity khác hẳn với Effectivity cho các đối tượng khác đã nói trong phần EFFECTIVITY ở trên

Taskcard không có W/T, chỉ có Task card Effectivity Link mới có W/T

### requirement_header/ event_effectivity_link

Maintenance Requirement kết nối  với requirement_header/  event_effectivity_link thông qua bảng dữ liệu sau:

| Maintenance Requirement | Physically  performed | event_type  (XXXX) | event_key = Primary key of requirement (YYYY)A | Note |

| --- | --- | --- | --- | --- |

| Check Type | No | CHT | check_type.checkno_i |  |

| Internal Check | Yes | CHTI | check_type_int.check_intno_i |  |

| Document | Yes | DO | doc_header.docno_i |  |

| Part requirement | Yes | PARTREQ | part_requirement.part_requirementno_i |  |

| Task item revision | No | TI | msc_item.itemno_i |  |

| Taskcard revision | Yes (*) | TCREQLI | msc_requirement_tc_link.req_linkno_i | Taskcard will be physically performed except for X-controlled taskcard.<br>Taskcard không có W/T, chỉ có Task card Effectivity Link mới có W/T |

### SQL

Đối với Maintenance Requirement (REQH)

JOIN requirement_header rh ON rh.event_type = 'XXXX' AND YYYY = rh.event_key

JOIN worktemplate_link wl ON rh.requirement_headerno_i = wl.event_key  AND wl.event_type = 'REQH'

JOIN work_template wt ON wl.wtno_i  = wt.wtno_i

JOIN event_template et ON wt.wtno_i = et.wtno_i AND et.revision_status = 1

JOIN wo_header wh ON et.event_perfno_i  = wh.event_perfno_i

Đối với Effectivity Link (EFL)

JOIN event_effectivity_link eel ON eel.event_type = 'XXXX' AND YYYY = eel.event_key

JOIN worktemplate_link wl ON eel. effectivity_linkno_i = wl.event_key  AND wl.event_type = 'EFL'

JOIN work_template wt ON wl.wtno_i  = wt.wtno_i

JOIN event_template et ON wt.wtno_i = et.wtno_i AND et.revision_status = 1

JOIN wo_header wh ON et.event_perfno_i  = wh.event_perfno_i

Đối với Part Removal Effectivity

``sql
SELECT pt.partno, pr. pr_effectivityno_i repl_eff_uid, pr.default_effectivity is_default,
`

wt.wtno_i wt_uid, et.revision wt_rev_no, et.template_revisionno_i wt_rev_uid,  wh.event_perfno_i

FROM part pt

JOIN part_removal_effectivity pr ON pt. partseqno_i = pr. partseqno_i

JOIN worktemplate_link wl ON pr. pr_effectivityno_i = wl.event_key  AND wl.event_type = 'PARE'

JOIN work_template wt ON wl.wtno_i  = wt.wtno_i

JOIN event_template et ON wt.wtno_i = et.wtno_i AND et.revision_status = 1

JOIN wo_header wh ON et.event_perfno_i  = wh.event_perfno_i

WHERE pt.partno = '2758'

ORDER BY pt.partno, repl_eff_uid, wt_uid, wt_rev_no

### WORKTEMPLATE DETAIL

### Giải thích

Một W/T gồm một hoặc nhiều Work step. Một Work step có nhiều thành phần gồm Description, Classification, Resource, Part request, Reference/ Links, Component change, Software change và Codes. Các thành phần này đều mang tính Planning

wo_text_description chính là workstep header. Các thành phần của W/step đều liên kết qua wo_text_description.descno_i. Các trường request_owner_amos_type, event_type có giá trị là 'WS' để tạo liên kết.

### SQL

Description of workstep in W/T

``sql
SELECT wt. template_number,  wt. template_type ,
`

wtd.header, wtd.text, wtd.text_html, wtc. critical_task, wtc. etops_relevant

FROM work_template wt

JOIN event_template et ON wt.wtno_i = et.wtno_i AND et.revision_status = 1

JOIN wo_header wh ON et.event_perfno_i  = wh.event_perfno_i

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i = wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN workstep_classification wtc ON wtd.descno_i = wtc.descno_i
`

``sql
WHERE wt. template_number like '213100-02-1' AND wt. template_type = 'C'
`

Reference and Links

``sql
SELECT wt. template_number,  wt. template_type ,
`

wtd.header, wtd.text, wtd.text_html, wtc. critical_task, wtc. etops_relevant,

dbl.link_type, dbl.destination_type, dbl.destination_key

FROM work_template wt

JOIN event_template et ON wt.wtno_i = et.wtno_i AND et.revision_status = 1

JOIN wo_header wh ON et.event_perfno_i  = wh.event_perfno_i

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i = wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN workstep_classification wtc ON wtd.descno_i = wtc.descno_i
`

``sql
LEFT JOIN db_link dbl ON CAST(wtd.descno_i AS VARCHAR)  = dbl.source_pk AND dbl.source_type = 'WS'
`

``sql
WHERE wt. template_number like '213100-02-1' AND wt. template_type = 'C'
`

Resources (Staff)

``sql
SELECT wh.event_perfno_i, wsl.workstep_linkno_i,  wsl.descno_i, rrt.resource_category, rrr.resource_quantity,  char_value
`

FROM wo_header wh

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i = wsl.event_perfno_i
`

``sql
LEFT JOIN rm_resource_request rrq ON wsl.descno_i = rrq.request_owner_amos_key and rrq.request_owner_amos_type = 'WS'
`

``sql
LEFT JOIN rm_resource_requirement rrr ON rrq.resource_request_noi = rrr.resource_request_noi
`

``sql
LEFT JOIN rm_resource_type rrt ON rrr.resource_type_noi = rrt.resource_type_no_i AND rrt.resource_category = 'STAFF'
`

``sql
LEFT JOIN rm_resource_constraint rrc ON rrr.resource_requirement_noi = rrc.resource_requirement_noi
`

WHERE wh.event_perfno_i = 7054447

Part request (của W/T)

``sql
SELECT wh.event_perfno_i , prtpl.partno, prtpl.qty
`

FROM wo_header

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i = wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN part_request_template prtpl ON wtd.descno_i = prtpl.event_key AND prtpl.event_type  = 'WS'
`

WHERE wh.event_perfno_i = -288732

### WORK STEP REPOSITORY

### Giải thích

wo_text_description chính là workstep header

### SQL

``sql
SELECT  wsr.workstepno_i,  wsr.workstep_revisionno_i ws_rev_uid, wsr.revision, wsr.revision_status,
`

wtd.descno_i, wtd.status wstep_status, --wtd.header, wtd.text, wtd.text_html,

CASE WHEN wh.event_perfno_i > 0 THEN 'WO'

WHEN wh.event_perfno_i < 0  THEN 'W/T'

ELSE ''

END used_in,

wh.event_perfno_i,

CASE  WHEN wh.event_perfno_i > 0 THEN wh.state ELSE '' END state

FROM workstep_revision wsr

JOIN wo_text_description wtd ON wsr.descno_i = wtd.descno_i AND wtd.workstep_type = 'R'

``sql
LEFT JOIN workstep_link wsl ON wtd.descno_i = wsl.descno_i
`

``sql
LEFT JOIN wo_header wh ON wsl.event_perfno_i = wh.event_perfno_i
`

ORDER BY wsr.workstepno_i, wsr.revision

Value

workstep_revision.revision_status: 0 - New, 1 - Active, 2 - Revised/ Archived.

wo_text_description. Status: 9 – deactivated.

## TIME REQUIREMENT

### Khái niệm

Cũng giống như Work template, T/REQ cũng có 2 level. Level cho chính Maintenance Requirement, Level cho Effectivity Link của Maintenance Requirement.

T/REQ của Effectivity link của task item (MMP) sẽ thừa hưởng từ T/REQ của task item (MMP)

T/REQ của Taskcard (OMP) thừa hưởng từ T/REQ của Task item (MMP)

T/REQ của Taskcard Effectivity Link thừa hưởng từ T/REQ của Task item Effectivity Link.

T/REQ có 2 kiểu (treq_interval_group) là Theshold và Interval. Một T/REQ có thể có một hoặc nhiều Threshold/ Interval group, mỗi Threshold/ Interval group lại có một hoặc nhiều Dimension group, mỗi Dimension group có một hoặc nhiều giới hạn (là những khối trong các ô đỏ ở hình trên)  theo các counter khác nhau.

Nếu giới hạn là Theshold dạng Within thì mới có Base line (và hiện tại thì MỘT giới hạn cũng chỉ có nhiều nhất là MỘT base line mà thôi), nếu base line dựa vào Value thì mới có Base line threshold (và hiện tại MỘT base line cũng chỉ có nhiều nhất MỘT baseline_threshold)

T/REQ có giá trị giới hạn ở treq_interval.amount_interval ngoại trừ T/REQ là Threshold dạng Before thì giá trị T/REQ nằm ở treq_interval.due

### Giải thích

treq_time_requirement là hub để liên kết T/REQ với Maintenance Requirement (và cũng là T/REQ revision), Effectivity Link và Maintenance Event tương ứng với treq_time_requirement.event_type là REQH, EFL và ME

Maintenance Requirement không link trực tiếp với treq_time_requirement mà thông qua requirement_header.

Effectivity Link của Maintenance Requirement không link trực tiếp với treq_time_requirement mà thông qua event_effectivity_link.

treq_interval.dimension_type có thể xác định được luôn là T/REQ là phần Theshold (W, B) hay Interval (I) mà không cần link đến treq_interval_group

treq_baseline:  chỉ có dữ liệu khi treq_interval.dimension_type = 'W'.  treq_interval có mối quan hệ 1: 0,1 với treq_baseline

treq_baseline_threshold: chỉ có dữ liệu khi treq_interval.dimension_type = 'W' và treq_baseline.based_on = 'V'. treq_baseline có mối quan hệ 1: 0,1 với treq_baseline_threshold.

treq_interval.due: áp dụng cho treq_interval.dimension_type = 'B' và khi đó treq_interval.amount_interval = -1

### requirement_header/ event_effectivity_link

Maintenance Requirement kết nối  với requirement_header/  event_effectivity_link thông qua bảng dữ liệu sau:

| Maintenance Requirement | Physically  performed | event_type  (XXXX) | event_key = Primary key of requirement (YYYY) | Note |

| --- | --- | --- | --- | --- |

| Check Type | No | CHT | check_type.checkno_i |  |

| Internal Check | Yes | CHTI | check_type_int.check_intno_i |  |

| Document | Yes | DO | doc_header.docno_i |  |

| Part requirement | Yes | PARTREQ | part_requirement.part_requirementno_i |  |

| Task item revision | No | TI | msc_item.itemno_i |  |

| Taskcard revision | Yes (*) | TCREQLI | msc_requirement_tc_link.req_linkno_i | Taskcard will be physically performed except for X-controlled taskcard |

### SQL

Đối với Maintenance Requirement (REQH)

JOIN requirement_header rh ON rh.event_type = 'XXXX' AND YYYY = rh.event_key

JOIN treq_time_requirement ttr ON rh.requirement_headerno_i = ttr.event_key AND ttr.event_type = 'REQH'

JOIN treq_interval_group tig ON  ttr.timerequirementno_i = tig.timerequirementno_i

JOIN treq_dimension_group tdg ON  tig.interval_groupno_i = tdg.interval_groupno_i

JOIN treq_interval tiv ON tiv.dimension_groupno_i = tdg.dimension_groupno_i

JOIN counter_definition ctd ON tiv.counter_defno_i = ctd.counter_defno_i

``sql
LEFT JOIN treq_baseline bsl ON tiv.intervalno_i = bsl.intervalno_i AND tiv.dimension_type = 'W'
`

``sql
LEFT JOIN treq_baseline_threshold bst ON bsl.baselineno_i = bst.baselineno_i AND bsl.based_on = 'V'
`

Đối với Effectivity Link (EFL)

JOIN event_effectivity_link eel ON eel.event_type = 'XXXX' AND YYYY = eel.event_key

JOIN treq_time_requirement ttr ON eel. effectivity_linkno_i = ttr.event_key  AND ttr.event_type = 'EFL'

JOIN treq_interval_group tig ON  ttr.timerequirementno_i = tig.timerequirementno_i

JOIN treq_dimension_group tdg ON  tig.interval_groupno_i = tdg.interval_groupno_i

JOIN treq_interval tiv ON tiv.dimension_groupno_i = tdg.dimension_groupno_i

JOIN counter_definition ctd ON tiv.counter_defno_i = ctd.counter_defno_i

``sql
LEFT JOIN treq_baseline bsl ON tiv.intervalno_i = bsl.intervalno_i AND tiv. dimension_type = 'W'
`

``sql
LEFT JOIN treq_baseline_threshold bst ON bsl.baselineno_i = bst.baselineno_i AND bsl.based_on = 'V'
`

Time requirement

SELECT ttr.timerequirementno_i,

tig.interval_groupno_i,

CASE WHEN tig.threshold = 'Y' THEN 'THRESHOLD ' ELSE 'INTERVAL ' END ||  ' GROUP: ' || tig.group_name  group_name,

tdg.dimension_groupno_i, 'DIMESION GROUP: ' || tdg.group_name dimension_group_name ,

tiv.intervalno_i, tiv.dimension_type, ctd.code, tiv.amount_interval, tiv.unit, tiv.due_at,

bsl.baselineno_i, bsl.based_on,

bst.baseline_thresholdno_i, bst.amount, bst.dimension

FROM treq_time_requirement ttr

JOIN treq_interval_group tig ON ttr.timerequirementno_i = tig.timerequirementno_i

JOIN treq_dimension_group tdg ON  tig.interval_groupno_i = tdg.interval_groupno_i

JOIN treq_interval tiv ON tdg.dimension_groupno_i = tiv.dimension_groupno_i

JOIN counter_definition ctd ON tiv.counter_defno_i = ctd.counter_defno_i

``sql
LEFT JOIN treq_baseline bsl ON tiv.intervalno_i = bsl.intervalno_i AND tiv.dimension_type = 'W'
`

``sql
LEFT JOIN treq_baseline_threshold bst ON bsl.baselineno_i = bst.baselineno_i AND bsl.based_on = 'V'
`

``sql
WHERE ttr.timerequirementno_i IN (190, 2767, 13662)
`

ORDER BY tig.interval_groupno_i, tdg.dimension_groupno_i, tiv.intervalno_i

Time requirement rút gọn thành text

SELECT ttr.timerequirementno_i,

STRING_AGG (A6.intv_group_text, chr(10) || chr(10) ORDER BY A6.intv_group_type) tr_text

FROM treq_time_requirement ttr

LEFT JOIN

``sql
(SELECT tig.interval_groupno_i, tig.timerequirementno_i,
`

CASE WHEN tig.threshold = 'Y' THEN 0 ELSE 1 END intv_group_type,

CASE WHEN tig.threshold = 'Y' THEN 'THRESHOLD ' ELSE 'INTERVAL ' END ||

'GROUP_' || tig.interval_groupno_i || chr(10) ||

STRING_AGG (A5.dimension_text, chr(10) ORDER BY A5.interval_groupno_i, A5.dimension_groupno_i) intv_group_text

FROM treq_interval_group tig

LEFT JOIN

``sql
(SELECT tdg.dimension_groupno_i, tdg.interval_groupno_i, '* DIMENSION GROUP_' || tdg.dimension_groupno_i || chr(10) ||
`

STRING_AGG (A4.intv_text, chr(10) ORDER BY A4.dimension_type, A4.intervalno_i) dimension_text

FROM treq_dimension_group tdg

LEFT JOIN

``sql
(SELECT tiv.dimension_groupno_i, tiv.intervalno_i, tiv.dimension_type,
`

CASE

WHEN tiv.dimension_type = 'W' THEN 'Within ' || ctd.code || ': ' || tiv.amount_interval ||

CASE

WHEN ctd.code = 'D' THEN ' ' || tiv.unit

ELSE ''

END ||

', based on '  ||

CASE

WHEN bsl.based_on = 'V' THEN  A3. baseline_value_text

WHEN bsl.based_on = 'E' THEN 'Effective Date'

WHEN bsl.based_on = 'M' THEN 'Manufacturing Date'

WHEN bsl.based_on = 'D' THEN 'Delivery Date'

WHEN bsl.based_on = 'S' THEN 'Issue Date'

WHEN bsl.based_on = 'F' THEN 'First Flight Date'

WHEN bsl.based_on = 'P' THEN 'Maintenance Event'

WHEN bsl.based_on = 'L' THEN 'Last Overhaul Date'

ELSE bsl.based_on

END

WHEN tiv.dimension_type = 'B' THEN 'Before ' ||

CASE

WHEN ctd.code = 'D' THEN TO_CHAR(date '1971-12-31' + tiv.due_at, 'dd-Mon-yyyy')

ELSE ctd.code || ': ' || tiv.due_at

END

WHEN tiv.dimension_type = 'I' THEN ctd.code || ': ' || tiv.amount_interval ||

CASE

WHEN ctd.code = 'D' THEN ' ' || tiv.unit

ELSE ''

END

ELSE ' '

END intv_text

FROM treq_interval tiv

``sql
LEFT JOIN counter_definition ctd ON tiv.counter_defno_i = ctd.counter_defno_i
`

``sql
LEFT JOIN treq_baseline bsl ON tiv.intervalno_i = bsl.intervalno_i AND tiv.dimension_type = 'W'
`

LEFT JOIN

``sql
(SELECT bst.baselineno_i, STRING_AGG (DISTINCT bst.dimension || ': '  || bst.amount , ', ') baseline_value_text
`

FROM treq_baseline_threshold bst

GROUP BY baselineno_i) A3 ON bsl.baselineno_i = A3.baselineno_i AND bsl.based_on = 'V'

) A4 ON tdg.dimension_groupno_i = A4.dimension_groupno_i

GROUP BY tdg.dimension_groupno_i) A5 ON tig.interval_groupno_i = A5.interval_groupno_i

GROUP BY tig.interval_groupno_i) A6 ON ttr.timerequirementno_i = A6.timerequirementno_i

GROUP BY ttr.timerequirementno_i

## REQUIREMENT LINK

Requirement link là hub để link giữa các Requirement/ Effectivity Link và Requirement/ Effectivity Link

Mối quan hệ Requirement và Effectivity Link thì tham khảo phần Effectivity Link và Effectivity (phần trước)

Requirement_link.code chưa loại liên kết (relation): IN – Performed in, PD - Performed by, W – Performed with,…

Requirement/ Effectivity Link liên kết với requirement_link.source/ target theo bảng sau

| Maintenance Requirement/ Effectivity link | Source_mimetype/ Target_ mimetype  (XXXX) | Source/ Target= Primary key of Requirement/ Effectivity link (YYYY) | Note |

| --- | --- | --- | --- |

| Internal Check | CHTI | check_type_int.check_intno_i |  |

| Document | DO | doc_header.docno_i |  |

| Part requirement | PARTREQ | part_requirement.part_requirementno_i |  |

| Taskcard revision | TCREQLI | msc_requirement_tc_link.req_linkno_i |  |

| Taskcard Header | TCREQLIH | msc_req_link_header.req_link_headerno_i | Taskcard Header = Root of Taskcard và vì thế <br>không có Effectivity link |

| Effectivity Link | EFL | event_effectivity_link. effectivity_linkno_i |  |

### SQL

Taskcard với Requirement

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no,

A1.sr_eff_link  eff_link1,

CASE

WHEN A1.code = 'B' THEN 'XXXX (B)'

WHEN A1.code = 'IN' THEN 'Performed in (IN)'

WHEN A1.code = 'PD' THEN 'Performed by (PD)'

WHEN A1.code = 'W' THEN 'Performed with (W)'

ELSE 'XXXXXX (' || A1.code || ')'

END relation, A1.tg_type tg_type, A1.tg_ref tg_ref, A1.tg_eff_link eff_link2

FROM msc_maintenance_program mp

JOIN msc_mp_link mml ON mp.mpno_i = mml.mpno_i_requirement

JOIN msc_maintenance_program op ON mml.mpno_i_operator = op.mpno_i

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

LEFT JOIN

(

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'DOC' tg_type,
`

dh.doc_type || ' ' || dh.docno  || ' / ' || dh.revision || ' / ' || dh.issued_by tg_ref, NULL tg_eff_link

FROM requirement_link rl

JOIN doc_header dh ON rl.source_mimetype = 'TCREQLI' AND rl.target = dh.docno_i AND rl.target_mimetype = 'DO'

UNION ALL

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'PART REQ' tg_type, prq.title tg_ref, NULL tg_eff_link
`

FROM requirement_link rl

JOIN part_requirement prq ON rl.source_mimetype = 'TCREQLI' AND rl.target = prq.part_requirementno_i AND rl.target_mimetype = 'PARTREQ'

UNION ALL

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'INT CHECK' tg_type, ich.internal_check tg_ref, NULL tg_eff_link
`

FROM requirement_link rl

JOIN check_type_int ich ON rl.source_mimetype = 'TCREQLI' AND rl.target = ich.check_intno_i AND rl.target_mimetype = 'CHTI'

UNION ALL

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'TC HEADER' tg_type, tsk.taskcardno || ' / ' || ihd.title tg_ref, NULL tg_eff_link
`

FROM requirement_link rl

JOIN msc_req_link_header rlh ON rl.source_mimetype = 'TCREQLI' AND rl.target = rlh.req_link_headerno_i AND rl.target_mimetype = 'TCREQLIH'

JOIN msc_item_header ihd ON rlh.item_headerno_i = ihd.item_headerno_i

JOIN msc_taskcard tsk ON ihd.taskcardno_i = tsk.taskcardno_i

) A1 ON rtl.req_linkno_i = A1.rq_source

Taskcard với Requirement Effectivity Link

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no,

A1.sr_eff_link  eff_link1,

CASE

WHEN A1.code = 'B' THEN 'XXXX (B)'

WHEN A1.code = 'IN' THEN 'Performed in (IN)'

WHEN A1.code = 'PD' THEN 'Performed by (PD)'

WHEN A1.code = 'W' THEN 'Performed with (W)'

ELSE 'XXXXXX (' || A1.code || ')'

END relation, A1.tg_type tg_type, A1.tg_ref tg_ref, A1.tg_eff_link eff_link2

FROM msc_maintenance_program mp

JOIN msc_mp_link mml ON mp.mpno_i = mml.mpno_i_requirement

JOIN msc_maintenance_program op ON mml.mpno_i_operator = op.mpno_i

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

LEFT JOIN

(

``sql
SELECT rl.source rq_source, NULL sr_eff_link,  rl.code, 'DOC' tg_type,
`

dh.doc_type || ' ' || dh.docno  || ' / ' || dh.revision || ' / ' || dh.issued_by tg_ref , eff.effectivityno_i || ' / ' || eff.title tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'TCREQLI' AND rl.target = eel.effectivity_linkno_i AND rl.target_mimetype = 'EFL'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN doc_header dh ON eel.event_type = 'DO' AND eel.event_key = dh.docno_i

UNION ALL

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'PART REQ' tg_type, prq.title tg_ref , eff.effectivityno_i || ' / ' || eff.title tg_eff_link
`

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'TCREQLI' AND rl.target = eel.effectivity_linkno_i AND rl.target_mimetype = 'EFL'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN part_requirement prq ON eel.event_type = 'PARTREQ' AND eel.event_key = prq.part_requirementno_i

UNION ALL

``sql
SELECT rl.source rq_source, NULL sr_eff_link, rl.code, 'INT CHECK' tg_type, ich.internal_check tg_ref, eff.effectivityno_i || ' / ' || eff.title tg_eff_link
`

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'TCREQLI' AND rl.target = eel.effectivity_linkno_i AND rl.target_mimetype = 'EFL'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN check_type_int ich ON eel.event_type = 'CHTI' AND eel.event_key = ich.check_intno_i

) A1 ON rtl.req_linkno_i = A1.rq_source

Taskcard Effectivity Link với Requirement

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no,

A1.sr_eff_link  eff_link1,

CASE

WHEN A1.code = 'B' THEN 'XXXX (B)'

WHEN A1.code = 'IN' THEN 'Performed in (IN)'

WHEN A1.code = 'PD' THEN 'Performed by (PD)'

WHEN A1.code = 'W' THEN 'Performed with (W)'

ELSE 'XXXXXX (' || A1.code || ')'

END relation, A1.tg_type tg_type, A1.tg_ref tg_ref, A1.tg_eff_link eff_link2

FROM msc_maintenance_program mp

JOIN msc_mp_link mml ON mp.mpno_i = mml.mpno_i_requirement

JOIN msc_maintenance_program op ON mml.mpno_i_operator = op.mpno_i

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

LEFT JOIN

(

``sql
SELECT eel.event_key rq_source, eff.effectivityno_i || ' / ' || eff.title sr_eff_link,
`

rl.code, 'DOC' tg_type, dh.doc_type || ' ' || dh.docno  || ' / ' || dh.revision || ' / ' || dh.issued_by tg_ref, NULL tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'EFL' AND rl.source = eel.effectivity_linkno_i AND eel.event_type = 'TCREQLI'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN doc_header dh ON rl.target = dh.docno_i AND rl.target_mimetype = 'DO'

UNION ALL

``sql
SELECT eel.event_key rq_source, eff.effectivityno_i || ' / ' || eff.title sr_eff_link,
`

rl.code, 'PART REQ' tg_type, prq.title tg_ref, NULL tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'EFL' AND rl.source = eel.effectivity_linkno_i AND eel.event_type = 'TCREQLI'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN part_requirement prq ON rl.target = prq.part_requirementno_i AND rl.target_mimetype = 'PARTREQ'

UNION ALL

``sql
SELECT eel.event_key rq_source, eff.effectivityno_i || ' / ' || eff.title sr_eff_link,
`

rl.code, 'INT CHECK' tg_type, ich.internal_check tg_ref, NULL tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'EFL' AND rl.source = eel.effectivity_linkno_i AND eel.event_type = 'TCREQLI'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN check_type_int ich ON rl.target = ich.check_intno_i AND rl.target_mimetype = 'CHTI'

UNION ALL

``sql
SELECT eel.event_key rq_source, eff.effectivityno_i || ' / ' || eff.title sr_eff_link,
`

rl.code, 'TC HEADER' tg_type, tsk.taskcardno || ' / ' || ihd.title tg_ref, NULL tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel ON rl.source_mimetype = 'EFL' AND rl.source = eel.effectivity_linkno_i AND eel.event_type = 'TCREQLI'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i

JOIN msc_req_link_header rlh ON rl.target = rlh.req_link_headerno_i AND rl.target_mimetype = 'TCREQLIH'

JOIN msc_item_header ihd ON rlh.item_headerno_i = ihd.item_headerno_i

JOIN msc_taskcard tsk ON ihd.taskcardno_i = tsk.taskcardno_i

) A1 ON rtl.req_linkno_i = A1.rq_source

Taskcard Effectivity Link với Requirement Effectivity Link

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no,

A1.sr_eff_link  eff_link1,

CASE

WHEN A1.code = 'B' THEN 'XXXX (B)'

WHEN A1.code = 'IN' THEN 'Performed in (IN)'

WHEN A1.code = 'PD' THEN 'Performed by (PD)'

WHEN A1.code = 'W' THEN 'Performed with (W)'

ELSE 'XXXXXX (' || A1.code || ')'

END relation, A1.tg_type tg_type, A1.tg_ref tg_ref, A1.tg_eff_link eff_link2

FROM msc_maintenance_program mp

JOIN msc_mp_link mml ON mp.mpno_i = mml.mpno_i_requirement

JOIN msc_maintenance_program op ON mml.mpno_i_operator = op.mpno_i

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

LEFT JOIN

(

SELECT eel1.event_key rq_source,

eff1.effectivityno_i || ' / ' || eff1.title sr_eff_link,

rl.code, 'DOC' tg_type, dh.doc_type || ' ' || dh.docno  || ' / ' || dh.revision || ' / ' || dh.issued_by tg_ref,

eff2.effectivityno_i || ' / ' || eff2.title tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel1 ON rl.source_mimetype = 'EFL' AND rl.source = eel1.effectivity_linkno_i AND eel1.event_type = 'TCREQLI'

JOIN event_effectivity eff1 ON eel1.effectivityno_i = eff1.effectivityno_i

JOIN event_effectivity_link eel2 ON rl.target_mimetype = 'EFL' AND rl.target = eel2.effectivity_linkno_i AND eel2.event_type = 'DO'

JOIN event_effectivity eff2 ON eel2.effectivityno_i = eff2.effectivityno_i

JOIN doc_header dh ON eel2.event_key = dh.docno_i

UNION ALL

SELECT eel1.event_key rq_source,

eff1.effectivityno_i || ' / ' || eff1.title sr_eff_link,

rl.code, 'PART REQ' tg_type, prq.title tg_ref,

eff2.effectivityno_i || ' / ' || eff2.title tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel1 ON rl.source_mimetype = 'EFL' AND rl.source = eel1.effectivity_linkno_i AND eel1.event_type = 'TCREQLI'

JOIN event_effectivity eff1 ON eel1.effectivityno_i = eff1.effectivityno_i

JOIN event_effectivity_link eel2 ON rl.target_mimetype = 'EFL' AND rl.target = eel2.effectivity_linkno_i AND eel2.event_type = 'PARTREQ'

JOIN event_effectivity eff2 ON eel2.effectivityno_i = eff2.effectivityno_i

JOIN part_requirement prq ON eel2.event_key = prq.part_requirementno_i

UNION ALL

SELECT eel1.event_key rq_source,

eff1.effectivityno_i || ' / ' || eff1.title sr_eff_link,

rl.code, 'INT CHECK' tg_type, ich.internal_check tg_ref,

eff2.effectivityno_i || ' / ' || eff2.title tg_eff_link

FROM requirement_link rl

JOIN event_effectivity_link eel1 ON rl.source_mimetype = 'EFL' AND rl.source = eel1.effectivity_linkno_i AND eel1.event_type = 'TCREQLI'

JOIN event_effectivity eff1 ON eel1.effectivityno_i = eff1.effectivityno_i

JOIN event_effectivity_link eel2 ON rl.target_mimetype = 'EFL' AND rl.target = eel2.effectivity_linkno_i AND eel2.event_type = 'CHTI'

JOIN event_effectivity eff2 ON eel2.effectivityno_i = eff2.effectivityno_i

JOIN check_type_int ich ON eel2.event_key = ich.check_intno_i

) A1 ON rtl.req_linkno_i = A1.rq_source

## EVENT HEADER

Ngoài các maintenance event từ các Requirement (Taskcard, Check, Part requirement, Document) thì AMOS còn tạo ra một loại Event đặc biệt là Replacement Event. Replacement Event được sinh ra nhằm tối ưu công tác planning cho các Part requirement và Document dạng Replacement required (nghĩa là các Part requirement và Document được thực hiện ở Shop, MRO chỉ tháo thiết bị xuống khỏi máy bay để gửi đi Shop thực hiện bảo dưỡng off-wing).

Một replacement event cho một thiết bị con không phải là LRU sẽ được quản lý bằng replacement event của next higher assembly. Một event dạng này có thể liên kết với một hoặc nhiều Part requirement và Document dạng “replacement required”. Trong tài liệu này, có thể xem Replacement Event xuất phát từ Requiment tên là Part replacement.

Ngoài các Maintenance Requirement thì AMOS còn sử dụng một khái niệm Root of Requirement. Mỗi maintenace requirement đều có root với mapping như sau:

| Requirement | Primary key of Requirement | Primary key of Root of Requirement | Note |

| --- | --- | --- | --- |

| Taskcard revision | msc_requirement_tc_link.req_linkno_i | msc_req_link_header.req_link_headerno_i | Taskcard header được xem là Root of taskcard revision<br>(msc_req_link_header là root của msc_requirement_tc_link) |

| Internal check | check_type_int.check_intno_i | check_type.checkno_i | Check Type được xem là root của Internal Check<br>(check_type is the root of check_type_int) |

| Document | doc_header.docno_i | doc_header.docno_i | Root of Requiremet = Requirement |

| Part requirement | part_requirement.part_requirementno_i | part_requirement.part_requirementno_i | Root of Requiremet = Requirement |

| Part replacement | part.partseqno_i | part.partseqno_i | Root of Requiremet = Requirement |

mevt_header được phát sinh từ Root of Requirement. mevt_header thể hiện danh sách các đối tượng (reference, nghĩa là máy bay, thiết bị) thỏa mãn yêu cầu về Ac type/ Part number của các Effectivity gắn với requirement (không cần phải thỏa mãn Effectivity).

mevt_effectivity thể hiện trạng thái hiện tại của maintenance event cùng với effectivity, worktemplate, time requirement gắn với event đó. revision_type và revision_key là tổ hợp nối tới revision của requirement (trong các requirement của AMOS thì chỉ có taskcard là AMOS revision controlled mà thôi). Applicable_status thể hiện việc event đó có áp dụng hay không (Y/N). status column được dùng để kiểm tra thông tin thuộc về một maintenance requirement còn khả dụng hay đã hết khả dụng  0: active 9: inactive (archived). Lưu ý một Taskcard header có thể có nhiều Taskcard revision nên khi muốn xác định các thông tin mevt_effectivity của một taskcard event thì ngoài việc xác định mevt_header.mevt_headerno_i, còn phải xác định cả taskcard revision của event.

Root of Maintenance Requirement kết nối với mevt_header thông qua mevt_header.mevt_type và mevt_header.mevt_key như sau:

| Root of Requirement | mevt_type  (XXXX) | mevt_key = primary key of root of requirement (YYYY) | Note |

| --- | --- | --- | --- |

| Root of Taskcard revision | TCREQLIH | msc_req_link_header.req_link_headerno_i | Root of Taskcard revision = Taskcard Header |

| Root of Internal Check | CHT | check_type.checkno_i | Root of Internal Check = Check Type |

| Document | DO | doc_header.docno_i |  |

| Part requirement | PARTREQ | part_requirement.part_requirementno_i |  |

| Part replacement | PA_INT | part.partseqno_i |  |

Đối tượng (reference) của Maintenance Requirement được xác định thông qua mevt_header.ref_type và mevt_header.ref_key như sau

| Reference | ref_type | ref_key = id of aircraft/ rotables | Note |

| --- | --- | --- | --- |

| Aircraft | AC_INT | aircraft.aircraftno_i |  |

| Rotables | RO | rotables.psn |  |

### SQL

General

JOIN mevt_header meh ON meh.mevt_type = 'XXXX' AND YYYY = meh.mevt_key

``sql
LEFT JOIN aircraft ac ON meh.ref_type = 'AC_INT' AND meh.ref_key = ac.aircraftno_i
`

``sql
LEFT JOIN rotables ro ON meh.ref_type = 'RO' AND meh.ref_key = ro.psn
`

``sql
LEFT JOIN mevt_effectivity mee ON meh.mevt_headerno_i = mee.mevt_headerno_i
`

``sql
LEFT JOIN event_effectivity_link eel ON mee.effectivity_linkno_i = eel.effectivity_linkno_i
`

``sql
LEFT JOIN event_template et ON mee.template_revisionno_i = et.template_revisionno_i
`

``sql
LEFT JOIN treq_time_requirement ttr ON mee.timerequirementno_i = ttr.timerequirementno_i
`

Document

SELECT

dh.docno_i, dh.docno, dh.doc_type, dh.revision, dh.issued_by,

meh.mevt_headerno_i, ac.ac_registr, ro.partno, ro.serialno,

mee.mevt_effectivityno_i, mee.revision_key, mee.revision_type, mee.status,

eel.effectivity_linkno_i, eel.effectivityno_i, et.template_revisionno_i, ttr.timerequirementno_i

FROM doc_header dh

JOIN mevt_header meh ON meh.mevt_type = 'DO' AND dh.docno_i = meh.mevt_key

``sql
LEFT JOIN aircraft ac ON meh.ref_type = 'AC_INT' AND meh.ref_key = ac.aircraftno_i
`

``sql
LEFT JOIN rotables ro ON meh.ref_type = 'RO' AND meh.ref_key = ro.psn
`

``sql
LEFT JOIN mevt_effectivity mee ON meh.mevt_headerno_i = mee.mevt_headerno_i
`

``sql
LEFT JOIN event_effectivity_link eel ON mee.effectivity_linkno_i = eel.effectivity_linkno_i
`

``sql
LEFT JOIN event_template et ON mee.template_revisionno_i = et.template_revisionno_i
`

``sql
LEFT JOIN treq_time_requirement ttr ON mee.timerequirementno_i = ttr.timerequirementno_i
`

WHERE dh.docno_i = 51453

ORDER BY docno_i,  ac_registr, partno, serialno

--amos://DO.51453&:=;A350-57-P008

Taskcard header

SELECT

rlh.req_link_headerno_i, meh.mevt_headerno_i, ac.ac_registr,  ro.partno, ro.serialno,

mee.mevt_effectivityno_i, mee.revision_type, mee.revision_key, mee.status, mee.applicable_status,

eel.effectivity_linkno_i, eel.effectivityno_i, et.template_revisionno_i, ttr.timerequirementno_i

FROM msc_req_link_header rlh

JOIN mevt_header meh ON meh.mevt_type = 'TCREQLIH' AND rlh.req_link_headerno_i = meh.mevt_key

``sql
LEFT JOIN aircraft ac ON meh.ref_type = 'AC_INT' AND meh.ref_key = ac.aircraftno_i
`

``sql
LEFT JOIN rotables ro ON meh.ref_type = 'RO' AND meh.ref_key = ro.psn
`

``sql
LEFT JOIN mevt_effectivity mee ON meh.mevt_headerno_i = mee.mevt_headerno_i
`

``sql
LEFT JOIN event_effectivity_link eel ON mee.effectivity_linkno_i = eel.effectivity_linkno_i
`

``sql
LEFT JOIN event_template et ON mee.template_revisionno_i = et.template_revisionno_i
`

``sql
LEFT JOIN treq_time_requirement ttr ON mee.timerequirementno_i = ttr.timerequirementno_i
`

WHERE tch.req_link_headerno_i = 4001

ORDER BY req_link_headerno_i, ac_registr, partno, serialno, revision_type, revision_key, effectivity_linkno_i

--amos://TCREQLI.39205&:=;215222-01-1-1/01

--amos://EFL.247960&:=;HVN-32S

--amos://TCREQLI.4001&:=;215222-01-1/00

--amos://EFL.56577&:=;HVN-32S

Effectivity Link, W/T, T/REQ (hiện tại) của Taskcard event

``sql
SELECT rtl.taskcardno, rtl.revision_no, rtl.req_linkno_i, mee.*
`

FROM wo_header wh

JOIN wo_event_link wel ON wh.event_perfno_i = wel.event_perfno_i

JOIN msc_requirement_tc_link rtl ON wel.event_type = 'MET' AND wel.event_key_parent = rtl.req_linkno_i

JOIN mevt_effectivity mee ON mee.applicable_status = 'Y' AND wel.mevt_headerno_i = mee.mevt_headerno_i AND

mee.revision_type = 'TCREQLI' AND mee.revision_key = rtl.req_linkno_i

WHERE wh.event_perfno_i = 7245224

Effectivity Link, W/T, T/REQ (hiện tại) của các loại event xuất phát từ Requirement khác (không phải Taskcard)

SELECT  mee.*

FROM wo_header wh

JOIN wo_event_link wel ON wh.event_perfno_i = wel.event_perfno_i

JOIN mevt_effectivity mee ON mee.applicable_status = 'Y' AND wel.mevt_headerno_i = mee.mevt_headerno_i

``sql
WHERE wh.event_perfno_i IN (7314666, 6747766 )
`

--  amos://ME.6747766&:=;EO-2017-3417

--  BO (BORESCOPE INSPECTION) / 724000-I1-1 BSI CBC & HPT S1 VANES/ V2533-A5 / V11700

## EVENT

wo_event_link là hub của việc liên kết các Requirement và Event.

wo_event_link.pending_status quyết định event đó là historic (<0) hay pending (=0) hay future event (>0), trong khi  wo_header. template_revisionno_i  chứa mối liên hệ với W/T mà wo được generate ra.

Bên cạnh các maintenance event từ các Requirement (Taskcard, Check, Part requirement, Document) thì AMOS còn tạo ra một loại Event đặc biệt là Replacement Event. Replacement Event được sinh ra nhằm tối ưu công tác planning cho các Part requirement và Document dạng Replacement required (nghĩa là các Part requirement và Document được thực hiện ở Shop, MRO chỉ tháo thiết bị xuống khỏi máy bay để gửi đi Shop thực hiện bảo dưỡng off-wing).

Một replacement event cho một thiết bị con không phải là LRU sẽ được thay bằng replacement event của next higher assembly. Một event dạng này có thể liên kết với một hoặc nhiều Part requirement và Document dạng “replacement required”. Trong tài liệu này, có thể xem Replacement Event xuất phát từ Requiment tên là Part replacement.

Ngoài các Maintenance Requirement thì AMOS còn sử dụng một khái niệm Root of Requirement. Mỗi maintenace requirement đều có root với mapping như sau:

| Requirement | Primary key of Requirement | Primary key of Root of Requirement | Note |

| --- | --- | --- | --- |

| Taskcard revision | msc_requirement_tc_link.req_linkno_i | msc_req_link_header.req_link_headerno_i | Taskcard header được xem là Root of taskcard<br>(msc_req_link_header là root của msc_requirement_tc_link) |

| Internal check | check_type_int.check_intno_i | check_type.checkno_i | Check Type được xem là root của Internal Check<br>(check_type is the root of check_type_int) |

| Document | doc_header.docno_i | doc_header.docno_i | Root of Requiremet = Requirement |

| Part requirement | part_requirement.part_requirementno_i | part_requirement.part_requirementno_i | Root of Requiremet = Requirement |

| Part replacement | part.partseqno_i | part.partseqno_i | Root of Requiremet = Requirement |

Có thể kết nối từ các Requirement đến Event bằng một trong 3 cách. Việc chọn cách nào là tùy vào từng trường hợp

Phương án 1:

Maintenance Requirement kết nối với wo_event_link như sau

| Requirement | event_type  (XXXX) | event_key_parent = Primary key of requirement (YYYY) | Note |

| --- | --- | --- | --- |

| Taskcard revision | MET | msc_requirement_tc_link.req_linkno_i | except for X-controlled taskcard. |

| Internal Check | MEC | check_type_int.check_intno_i |  |

| Document | MED | doc_header.docno_i |  |

| Part requirement | MEP | part_requirement.part_requirementno_i |  |

| Part replacement (*) | MER | part.partseqno_i | Loại requirement thứ cấp, gồm một phần của Document và Part requirement. |

### SQL

JOIN wo_event_link wel ON wel.event_type = 'XXXX' AND YYYY = wel.event_key_parent

JOIN wo_header wh ON wel.event_perfno_i = wh.event_perfno_i

### Một số ví dụ

Taskcard revision:

``sql
SELECT wh.event_perfno_i, 'TC ' || rtl.taskcardno  || '/ ' || rlh.title  || ' (' ||  rtl.revision_no || ')/ ' || omp.mpno  AS ref
`

FROM wo_header wh

``sql
LEFT JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i
`

``sql
LEFT JOIN msc_requirement_tc_link rtl ON wel.event_type = 'MET' AND wel.event_key_parent = rtl.req_linkno_i
`

``sql
LEFT JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i
`

``sql
LEFT JOIN msc_maintenance_program omp ON rtl.mpno_i_operator = omp.mpno_i
`

``sql
WHERE wh.event_perfno_i IN (6188445, 6044141)
`

Internal Check:

``sql
SELECT wh.event_perfno_i, 'CHECK ' || cht.check_type || '/ ' || ich .internal_check  AS ref
`

FROM wo_header wh

``sql
LEFT JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i
`

``sql
LEFT JOIN check_type_int ich ON wel.event_type = 'MEC' AND wel.event_key_parent = ich.check_intno_i
`

``sql
LEFT JOIN check_type cht ON ich.checkno_i= cht.checkno_i
`

WHERE wh.event_perfno_i = 6662053

Doc (on-wing):

``sql
SELECT wh.event_perfno_i, 'DOC ' || doc.doc_type || ' ' || doc.docno || ' REV ' || doc.revision || ' (' || doc.issued_by || ')' AS ref
`

FROM wo_header wh

``sql
LEFT JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i
`

``sql
LEFT JOIN doc_header doc ON wel.event_type = 'MED' AND wel.event_key_parent = doc.docno_i
`

WHERE wh.event_perfno_i = 6661737

Part requirement (on wing):

``sql
SELECT wh.event_perfno_i, 'PART_REQ ' || prqm.title ||  '/ ' || rqt.requirement  || '-' || rqt.description AS ref
`

FROM wo_header wh

``sql
LEFT JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i
`

``sql
LEFT JOIN part_requirement prqm ON wel.event_type = 'MEP' AND wel.event_key_parent = prqm.part_requirementno_i
`

``sql
LEFT JOIN requirement_type rqt ON prqm.type = rqt.requirement_typeno_i
`

WHERE wh.event_perfno_i = 7030789

Replacement (off-wing Doc/ Part requirement):

``sql
SELECT wh.event_perfno_i, 'REP ' || wh.comp_partno  || '/ ' || wh.comp_serialno || ' (' || prt.description || ')' AS ref
`

FROM wo_header wh

``sql
LEFT JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i
`

``sql
LEFT JOIN part prt ON wel.event_type = 'MER' AND wel.event_key_parent = prt.partseqno_i
`

WHERE wh.event_perfno_i = 6643558

Các công việc không còn lại (không link với Requirement đã liệt kê ở trên)

SELECT wh.event_perfno_i, 'MIS ' ||

CASE

WHEN wh.event_type = 'D'  THEN 'Document'

WHEN wh.event_type = 'R'  THEN 'Rotable Requirement'

WHEN wh.event_type = 'C'  THEN 'Check'

WHEN wh.event_type = 'T'  THEN 'Block Taskcard'

WHEN wh.event_type = 'Q'  THEN 'Single Running / On Demand Taskcard'

WHEN wh.event_type = 'V'  THEN 'Replacement Event'

WHEN wh.event_type = 'E'  THEN 'Change Order'

WHEN wh.event_type = 'O'  THEN 'Event Tracking WO'

WHEN wh.event_type = 'SV' THEN 'Shop Visit WO'

WHEN wh.event_type = 'SC' THEN 'Sim. Complaint WO'

WHEN wh.event_type = 'W'  THEN 'Finding WO'

WHEN wh.event_type = 'I'  THEN 'Import WO'

WHEN wh.event_type = 'P'  THEN 'Panel Workorder'

WHEN wh.event_type = 'J'  THEN 'JIC Workorder'

ELSE wh.event_type

END || '/ ' ||

CASE

WHEN wh.type ='P'  THEN 'Pilot report'

WHEN wh.type ='C'  THEN 'Cabin report'

WHEN wh.type ='M'  THEN 'Maintenance report'

WHEN wh.type ='S'  THEN 'Scheduled work'

WHEN wh.type ='T'  THEN 'Template'

WHEN wh.type ='PD' THEN 'Pending'

WHEN wh.type ='NT' THEN 'Non-Technical Task'

ELSE wh.type

END AS ref

FROM wo_header wh

``sql
WHERE wh.event_perfno_i  IN (7083295, 7075004, 7078014, 7023928, 6931070)
`

Tất cả event từ requirement

SELECT wh.event_perfno_i,

CASE

WHEN rtl.req_linkno_i IS NOT NULL THEN 'TC'

WHEN ich.check_intno_i IS NOT NULL THEN 'CHECK'

WHEN doc.docno_i IS NOT NULL THEN 'DOC'

WHEN prqm.part_requirementno_i IS NOT NULL THEN 'PART_REQ'

WHEN prt.partseqno_i IS NOT NULL THEN 'REP'

ELSE 'MIS'

END evnt_type,

CASE

WHEN rtl.req_linkno_i IS NOT NULL THEN rtl.taskcardno

WHEN ich.check_intno_i IS NOT NULL THEN cht.check_type

WHEN doc.docno_i IS NOT NULL THEN doc.doc_type

WHEN prqm.part_requirementno_i IS NOT NULL THEN prqm.title

WHEN prt.partseqno_i IS NOT NULL THEN wh.comp_partno

ELSE ''

END evnt_ref1,

CASE

WHEN rtl.req_linkno_i IS NOT NULL THEN  rlh.title

WHEN ich.check_intno_i IS NOT NULL THEN ich.internal_check

WHEN doc.docno_i IS NOT NULL THEN doc.docno

WHEN prqm.part_requirementno_i IS NOT NULL THEN rqt.requirement

WHEN prt.partseqno_i IS NOT NULL THEN wh.comp_serialno

ELSE ''

END evnt_ref2,

CASE

WHEN rtl.req_linkno_i IS NOT NULL THEN rtl.type

WHEN ich.check_intno_i IS NOT NULL THEN ''

WHEN doc.docno_i IS NOT NULL THEN  doc.revision

WHEN prqm.part_requirementno_i IS NOT NULL THEN  rqt.description

WHEN prt.partseqno_i IS NOT NULL THEN prt.description

ELSE ''

END evnt_ref3,

CASE

WHEN rtl.req_linkno_i IS NOT NULL THEN  omp.mpno

WHEN ich.check_intno_i IS NOT NULL THEN ''

WHEN doc.docno_i IS NOT NULL THEN  doc.issued_by

WHEN prqm.part_requirementno_i IS NOT NULL THEN ''

WHEN prt.partseqno_i IS NOT NULL THEN ''

ELSE ''

END evnt_ref4,

rtl.taskcard_description,

pr2.partno, pr2.qty, pr2.percentage,

prt2.description description, prt2.mat_class, prt2.tool

FROM wo_header wh

JOIN wo_event_link wel ON wh.event_perfno_i= wel.event_perfno_i

``sql
LEFT JOIN msc_requirement_tc_link rtl ON wel.event_type = 'MET' AND wel.event_key_parent = rtl.req_linkno_i
`

``sql
LEFT JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i
`

``sql
LEFT JOIN msc_maintenance_program omp ON rtl.mpno_i_operator = omp.mpno_i
`

``sql
LEFT JOIN check_type_int ich ON wel.event_type = 'MEC' AND wel.event_key_parent = ich.check_intno_i
`

``sql
LEFT JOIN check_type cht ON ich.checkno_i= cht.checkno_i
`

``sql
LEFT JOIN doc_header doc ON wel.event_type = 'MED' AND wel.event_key_parent = doc.docno_i
`

``sql
LEFT JOIN part_requirement prqm ON wel.event_type = 'MEP' AND wel.event_key_parent = prqm.part_requirementno_i
`

``sql
LEFT JOIN requirement_type rqt ON prqm.type = rqt.requirement_typeno_i
`

``sql
LEFT JOIN part prt ON wel.event_type = 'MER' AND wel.event_key_parent = prt.partseqno_i
`

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i= wsl.event_perfno_i
`

``sql
LEFT JOIN part_request_2 pr2 ON pr2.event_type = 'WSL' AND wsl.workstep_linkno_i  = pr2.event_key
`

``sql
LEFT JOIN part prt2 ON pr2.partno = prt2.partno
`

``sql
WHERE wh.ac_registr = 'A612' AND wel.pending_status = 0
`

ORDER BY evnt_type, evnt_ref1, evnt_ref2, evnt_ref3, evnt_ref4

Phương án 2:

Root requirement kết nối với wo_event_link như sau

| Root Requirement | event_type  (XXXX) | event_key_root = Primary key of Root of requirement (YYYY) | Note |

| --- | --- | --- | --- |

| Root of Taskcard revision | MET | msc_req_link_header.req_link_headerno_i | Root of Taskcard = Taskcard Header |

| Root of Internal Check | MEC | check_type.checkno_i | Root of Internal Check = Check Type |

| Document | MED | doc_header.docno_i |  |

| Part requirement | MEP | part_requirement.part_requirementno_i |  |

| Part replacement (*) | MER | part.partseqno_i | Loại requirement thứ cấp, gồm một phần của Document và Part requirement. |

### SQL

JOIN wo_event_link wel ON wel.event_type = 'XXXX' AND YYYY = wel.event_key_root

JOIN wo_header wh ON wel.event_perfno_i = wh.event_perfno_i

Phương án 3:

Root requirement không kết nối trực tiếp với wo_event_link mà kết nối thông qua mevt_header.

Root requirement kết nối với mevt_header như sau:

| Root of Requirement | mevt_type  (XXXX) | mevt_key = primary key of Root of maintenance event (YYYY) | Note |

| --- | --- | --- | --- |

| Root of Taskcard revision | TCREQLIH | msc_req_link_header.req_link_headerno_i | Root of Taskcard = Taskcard Header |

| Root of Internal Check | CHT | check_type.checkno_i | Root of Internal Check = Check Type |

| Document | DO | doc_header.docno_i |  |

| Part requirement | PARTREQ | part_requirement.part_requirementno_i |  |

| Part replacement | PA_INT | part.partseqno_i |  |

### SQL

JOIN mevt_header meh ON meh.mevt_type = 'XXXX' AND YYYY = meh.mevt_key

JOIN wo_event_link wel ON meh.mevt_headerno_i= wel. mevt_headerno_i

JOIN wo_header wh ON wel.event_perfno_i = wh.event_perfno_i

## WORK ORDER

Workorder chứa dữ liệu của một Worktemplate Revision hoặc của một event (bao gồm cả issued workorder từ các công việc không xuất phát từ Requirement, Scheduled work và các Pilot report/ Cabin Report/ Maintenance report)

| wo_header | wo_header | event_perfno_i | workorderno_display | type | Note |

| --- | --- | --- | --- | --- | --- |

| Work template | Managed W/T link đến Requirement và non-managed W/T như CR, JC, SH | < 0 | null | T | Xem phần Worktemplate detail ở phần trước |

| Event | Event (historic, pending, future) chưa có issued WO | > 0 | null | PD |  |

| Event | Event có issued workorder  và Scheduled/ Pilot report/ Cabin Report/ Maintenance report WO | > 0 | not null | S, P, <br>C, M | Event chưa có issued WO thì type = PD nhưng khi được chuyển thành issued WO thì chuyển sang S |

| Non technical task |  | > 0 | null | NT |  |

Với các wo có type = S, P, C, M thì event_type sẽ bỏ trống, còn lại thì event_type sẽ xác định loại của event như sau:

Event type is saved after issuing a workorder out of Maintenance Forecast

'D' ='Document'

'R' ='Rotable Requirement'

'C' ='Check'

'T' ='Block Taskcard'

'Q' ='Single Running / On Demand Taskcard'

'V' ='Replacement Event'

'E' ='Change Order'

'O' ='Event Tracking WO'

'I' ='Import WO'

'P' ='Panel Workorder'

'J' ='JIC Workorder'

'W' ='Finding WO'

'SV' ='Shop Visit WO'

'SC' ='Sim. Complaint WO'

'JP' ='Jobcard Panel'

In case of a Work Template Revision, the type is saved after the creation:

'TW' ='Standalone Work Template'

'JC' ='Jobcard'

'CD' ='Customer Requirement - Document'

'CC' ='Customer Requirement - Check'

'CT' ='Customer Requirement - Task'

'CP' ='Customer Requirement - Part'

'SH' ='Shopcard'

'CO' ='Customer Requirement Component'

### SQL

event type chi tiết của một event

``sql
SELECT wh.event_perfno_i, wtr.event_type typ1, wh.event_type typ2, wh.type typ3,
`

CASE

WHEN wtr.event_type IS NOT NULL AND TRIM(wtr.event_type) <> '' AND wtr.event_type <> 'TW'  THEN

CASE

WHEN wtr.event_type = 'JC' THEN 'Jobcard'

WHEN wtr.event_type = 'JP' THEN 'Jobcard Panel'

WHEN wtr.event_type = 'CD' THEN 'Customer Requirement - Document'

WHEN wtr.event_type = 'CC' THEN 'Customer Requirement - Check'

WHEN wtr.event_type = 'CT' THEN 'Customer Requirement - Task'

WHEN wtr.event_type = 'CP' THEN 'Customer Requirement - Part'

WHEN wtr.event_type = 'SH' THEN 'Shopcard'

WHEN wtr.event_type = 'CO' THEN 'Customer Requirement Component'

ELSE wtr.event_type

END

WHEN wh.event_type IS NOT NULL AND TRIM(wh.event_type) <> '' THEN

CASE

WHEN wh.event_type = 'D' THEN 'Document'

WHEN wh.event_type = 'R' THEN 'Rotable Requirement'

WHEN wh.event_type = 'C' THEN 'Check'

WHEN wh.event_type = 'T' THEN 'Block Taskcard'

WHEN wh.event_type = 'Q' THEN 'SRT/ODT'

WHEN wh.event_type = 'V' THEN 'Replacement Event'

WHEN wh.event_type = 'E' THEN 'Change Order'

WHEN wh.event_type = 'O' THEN 'Event Tracking WO'

WHEN wh.event_type = 'I' THEN 'Import WO'

WHEN wh.event_type = 'P' THEN 'Panel Workorder'

WHEN wh.event_type = 'J' THEN 'JIC Workorder'

WHEN wh.event_type = 'W' THEN 'Finding WO'

WHEN wh.event_type = 'SV' THEN 'Shop Visit WO'

WHEN wh.event_type = 'SC' THEN 'Sim. Complaint WO'

WHEN wh.event_type = 'JP' THEN 'Panel Jobcard'

ELSE wh.event_type

END

WHEN wh.type IS NOT NULL AND TRIM(wh.type) <> '' THEN

CASE

WHEN wh.type = 'P' THEN 'PIREP'

WHEN wh.type = 'C' THEN 'CABIN REP'

WHEN wh.type = 'M' THEN 'MAREP'

WHEN wh.type = 'S' THEN 'Scheduled'

ELSE wh.type

END

ELSE

'Workorder'

END evnt_type

FROM wo_header wh

``sql
LEFT JOIN event_template et ON  wh.template_revisionno_i = et.template_revisionno_i
`

``sql
LEFT JOIN work_template wt ON et.wtno_i  = wt.wtno_i
`

``sql
LEFT JOIN wo_header wtr ON et.event_perfno_i = wtr.event_perfno_i
`

``sql
WHERE wh.event_perfno_i IN (7733971, 7751212, 7836174, 7829476, 7703546, 7831359, 7694497)
`

### EVENT VÀ SOURCE W/T (W/T mà EVENT được tạo ra)

### SQL

FROM wo_header wh

JOIN event_template et ON  wh.template_revisionno_i  = et.template_revisionno_i

JOIN wo_header wh2 ON  et.event_perfno_i  = wh2.event_perfno_i

``sql
LEFT JOIN workstep_link wsl ON wh2.event_perfno_i = wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN workstep_classification wtc ON wsl.descno_i = wtc.descno_i
`

### WORKORDER CHO WORK TEMPLATE

Tham khảo phần Worktemplate detail ở phần WORKTEMPLATE

### WORKORDER CHO EVENT VÀ NON TECHNICAL TASK

WO loại này sẽ có 2 phần là Planning và Production. Phần Planning sẽ giống như dữ liệu của Worktemplate (ngoại trừ Part request nằm ở part_request_2 và link vào workstep_link).

Phần Production như sau

### Giải thích

Action có 2 loại: Loại là Normal action là con của Workstep và loại Special action là con của một Normal action khác. wo_text_action2: vẫn là bảng wo_text_action nhưng để nối sang chính wo_text_action để lấy các thông tin về các Special action.

wo_transfer để ghi nhận hạn của wo (một wo có thể có một hoặc nhiều lần gán hạn) và ghi nhận thông số liên quan đến close và report back.

| wo_transfer. transfer_type | wo_transfer_dimension.due_at | Số lần transfer | Ghi chú |

| --- | --- | --- | --- |

| T=TRANSFER | Due value | Không, Một hoặc nhiều | Hạn |

| E=EXTENSION | Due value | Không, Một hoặc nhiều | Hạn |

| C=CLOSE | Performed at value | Không hoặc Một | Thông số khi Thực hiện |

| R=REPORT_BACK | Reported back at value | Không hoặc Một | Thông số dùng Report back |

Lưu ý:

WO không xuất phát từ Requirement mới được tạo sẽ không có dữ liệu về transfer nhưng AMOS sẽ hiện hạn đúng bằng ngày mở.

Có 2 kiểu TRANSFER là Administrative Transfer và (Defer) Transfer. Administrative Transfer chỉ làm đổi hạn chức không hiện thị thành mục Transfer trên UI và không nối với Action nào cả.

Transfer luôn gắn với một action duy nhất và mỗi action cũng chỉ có một transfer duy nhất liên kết đến. Trong APN 1418 thì lại có thể thực hiện bằng 2 cách khác nhau: transfer ở mức WO và transfer ở mức Action. Khi transfer ở mức WO thì AMOS tự động tìm xem Action nào của Workstep còn mở  có sequence number thấp nhất chưa link với Transfer nào thì sẽ tạo transfer và link vào; trường hợp không tìm ra Action thì sẽ yêu cầu người dùng tạo Action và link vào W/S còn mở có sequence number thấp nhất. Transfer có 2 nhóm là Transfer và Defer Transfer.

Transfer cuối cùng link với Action của W/S có sequence number cao nhất sẽ gọi là ACTIVE TRANSFER; còn Transfer cuối cùng link với Action của W/S có sequence number không phải cao nhất sẽ gọi là TRANSFER IN PROGRESS.

Mỗi công việc sẽ có 2 quá trình khi đã hoàn thành là CLOSING và RELEASE. Khi công việc hoàn thành thì WO được close nhưng có thể có hoặc không việc RELEASE. Mỗi WO chỉ có duy nhất 1 lần release nên các thông số release sẽ ở bảng wo_header trong các trường release_xxxxxxx. Các WO không xuất phát từ Requirement sẽ có thông tin close ở wo_header trong khi số còn lại thông tin close ở wo_transfer.

wo_transfer. absolute_due_date, wo_transfer. absolute_due_time: Due (tuyệt đối)/ Performed/ Reported back theo dimension D, có giá trị là ngày nhật (giá trị due_at ở wo_transfer_dimension là giá trị tương đối theo thời điểm xuất xưởng nghĩa là theo D thì tương đối so với ngày xuất xưởng – manufacture date, theo các counter khác thì là giá trị tương đối so với 0).

Tương tự như workorder, part_request_2 có chứa định danh của part request của worktemplate mà nó được sinh ra (part_request_template) ở part_request_2.part_request_template_i

### SQL

Lấy workstep và action

``sql
SELECT wh.event_perfno_i, wtd.descno_i ws_uid, wtd.text ws_text,
`

wta.actionno_i act_uid, wta.text act_text, wta2.actionno_i spc_uid, wta2.text spc_text

FROM wo_header wh

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i= wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN wo_text_action wta ON wsl.workstep_linkno_i = wta.workstep_linkno_i
`

``sql
LEFT JOIN wo_text_action wta2 ON wta.actionno_i = wta2.parent_actionno_i
`

WHERE wh.event_perfno_i = 6179361

ORDER BY wh.event_perfno_i, wtd.descno_i, wta.actionno_i, wta2.actionno_i

Lấy part request

``sql
SELECT wh.event_perfno_i, wtd.descno_i ws_uid, wtd.text ws_text,
`

pr2.part_requestno_i, pr2.partno, pr2.initial_qty,

pr2.created_by, date '1971-12-31' + pr2.created_date created_date, pr2.mutator, date '1971-12-31' + pr2.mutation mutation_date

FROM wo_header wh

``sql
LEFT JOIN workstep_link wsl ON wh.event_perfno_i= wsl.event_perfno_i
`

``sql
LEFT JOIN wo_text_description wtd ON wsl.descno_i = wtd.descno_i
`

``sql
LEFT JOIN part_request_2 pr2 ON pr2.event_type = 'WSL' AND wsl.workstep_linkno_i = pr2.event_key
`

WHERE wh.event_perfno_i = 7986453

Lấy hạn, closing, reporting back (riêng close dành cho wo KHÔNG xuất phát từ requirement lại lấy close ở wo_header)

``sql
SELECT wh.event_perfno_i, wtx.event_transferno_i tx_uid, wtx.transfer_type, date '1971-12-31' + wtx.absolute_due_date abs_due_date, ctd.code, txd.due_at, wtx.is_last_transfer,
`

CASE WHEN ctd.code IS NULL THEN 'D' ELSE ctd.code END dim_code,

CASE WHEN ctd.code IS NULL THEN to_char(date '1971-12-31' + wh.issue_date, 'dd/mm/yyyy') ELSE

CASE

WHEN ctd.code = 'D' THEN

CASE

WHEN (txd.mfg_date IS NOT NULL) AND (txd.due_at IS NOT NULL) THEN

to_char(date '1971-12-31' + txd.mfg_date + CAST(FLOOR(txd.due_at/60/24) AS int) , 'dd/mm/yyyy') || ' ' ||

trim(to_char(floor(mod(CAST(txd.due_at AS int), 1440)/60),'00')) || ':' ||

trim(to_char(mod(mod(CAST(txd.due_at AS int), 1440),60),'00'))

ELSE to_char(date '1971-12-31' + wtx.absolute_due_date, 'dd/mm/yyyy')

END

WHEN ctd.code = 'H' THEN trim(to_char(floor(CAST(txd.due_at AS int)/60), '9999999')) || ':' || trim(to_char(mod(CAST(txd.due_at AS int), 60),'00'))

ELSE to_char(txd.due_at, '9999999D99')

END

END tx_value

FROM wo_header wh

``sql
LEFT JOIN wo_transfer wtx ON wh.event_perfno_i  = wtx.event_perfno_i
`

``sql
LEFT JOIN wo_transfer_dimension txd ON wtx.event_transferno_i  = txd.event_transferno_i
`

``sql
LEFT JOIN counter cnt ON txd.counterno_i  = cnt.counterno_i
`

``sql
LEFT JOIN counter_template ctt ON cnt.counter_templateno_i = ctt.counter_templateno_i
`

``sql
LEFT JOIN counter_definition ctd ON ctt.counter_defno_i = ctd.counter_defno_i
`

``sql
WHERE wh.event_perfno_i IN (6179361, 5351626, 5258283, 7017819)
`

ORDER BY wh.event_perfno_i, tx_uid, wtx.transfer_type, ctd.code, txd.due_at

Lấy time booking (user và tool)

``sql
SELECT wh.event_perfno_i, tcp.bookingno_i bk_uid, tcp.user_sign, tcp.qualification,
`

date'1971-12-31' + tcp.start_date start_date, tcp.start_time,

date'1971-12-31' + tcp.end_date end_date, tcp.end_time,

CAST( (tcp.end_date -tcp.start_date) * 24 + (tcp.end_time - tcp.start_time)/60.0 AS NUMERIC(8,2))  duration,

CASE WHEN tcp.psn IS NULL THEN 'MAN' else 'TOOL' END resource_type

FROM wo_header wh

``sql
LEFT JOIN time_captured tcp ON  wh.event_perfno_i = tcp.primkey
`

WHERE wh.event_perfno_i = 6179361

Lấy close/ release user

SELECT wh.event_perfno_i,

CASE

WHEN wh.release_sign IS NOT NULL THEN wh.release_sign

WHEN wh.mech_sign IS NOT NULL THEN wh.mech_sign

WHEN wtx.user_sign IS NOT NULL THEN wtx.user_sign

WHEN wtx.mech_sign IS NOT NULL THEN wtx.mech_sign

WHEN wt2.user_sign IS NOT NULL THEN wt2.user_sign

WHEN wt2.mech_sign IS NOT NULL THEN wt2.mech_sign

WHEN wt3.user_sign IS NOT NULL THEN wt3.user_sign

WHEN wt3.mech_sign IS NOT NULL THEN wt3.mech_sign

ELSE ''

END usr_sign,

CASE

WHEN wh.release_sign IS NOT NULL THEN 'H'

WHEN wh.mech_sign IS NOT NULL THEN 'H'

WHEN wtx.user_sign IS NOT NULL THEN 'C'

WHEN wtx.mech_sign IS NOT NULL THEN 'C'

WHEN wt2.user_sign IS NOT NULL THEN 'R'

WHEN wt2.mech_sign IS NOT NULL THEN 'R'

WHEN wt3.user_sign IS NOT NULL THEN 'L'

WHEN wt3.mech_sign IS NOT NULL THEN 'L'

ELSE ''

END src

FROM wo_header wh

``sql
LEFT JOIN wo_transfer wtx ON wh.event_perfno_i  = wtx.event_perfno_i  AND wtx.transfer_type = 'C'
`

``sql
LEFT JOIN wo_transfer wt2 ON wh.event_perfno_i  = wt2.event_perfno_i  AND wt2.transfer_type = 'R'
`

``sql
LEFT JOIN wo_transfer wt3 ON wh.event_perfno_i  = wt3.event_perfno_i  AND wt3.is_last_transfer = 'Y'
`

WHERE wh.event_perfno_i = 7031361

### TASK - TASKCARD - EVENT -WO

# CHƯƠNG TRÌNH BẢO DƯỠNG

## MASTER MAINTENANCE PROGRAM

### Giải thích

Mỗi task chỉ có một item nên mỗi task revision cũng có một item (quan hệ của msc_taskcard_version và msc_item là 1:1)

msc_maintenance_program, msc_mp_issue: dùng cho cả MMP lẫn OMP.

### SQL

SELECT

mp.mpno_i mmp_uid, mp.mpno mmp,

mpi.issueno_i mmp_iss_uid, mpi.issue_no mmp_iss_no,

mpr.revisionno_i mmp_rev_uid, mpr.revision_no mmp_rev_no,

date '1971-12-01' + mpr.revision_date rev_date, date '1971-12-31' + mpr.activation_date act_date,

tsk.taskcardno_i task_uid, tsk.taskcardno task_number, tsr.taskcard_verno_i task_rev_uid,

CASE

WHEN tsr.single_running = 'B' THEN 'Block Taskcard'

WHEN tsr.single_running = 'S' THEN 'Single Running Taskcard'

WHEN tsr.single_running = 'O' THEN 'On demand'

WHEN tsr.single_running = 'R' THEN 'Rotable Controlled'

WHEN tsr.single_running = 'D' THEN 'Document Controlled'

WHEN tsr.single_running = 'T' THEN 'Task Controlled'

WHEN tsr.single_running = 'C' THEN 'Check Controlled'

ELSE 'Unknown'

END task_type,

ti.item_title task_item, tsr.rev_title, tsr.revision_no tsk_revno, tsr.revision_reason, tsr.taskcard_status

FROM msc_maintenance_program mp

JOIN msc_mp_issue mpi ON mp.mpno_i = mpi.mpno_i

JOIN msc_mp_revision mpr ON mpi.issueno_i = mpr.issueno_i

JOIN msc_mprev_taskcards tv ON mpr.revisionno_i = tv.revisionno_i

JOIN msc_taskcard_version tsr ON tv.taskcard_verno_i = tsr.taskcard_verno_i

JOIN msc_taskcard tsk ON tsr.taskcardno_i = tsk.taskcardno_i

JOIN msc_item ti ON tsr.taskcard_verno_i = ti.taskcard_verno_i

``sql
WHERE mp.program_type = 'MP' AND mp.mpno = '32S' AND mpi.issue_no = '00' AND mpr.revision_no = '00'
`

ORDER BY mmp, mmp_iss_no, mmp_rev_no, task_number

## OPERATOR MAINTENANCE PROGRAM

### Giải thích

msc_mp_link là cầu nối link OMP và MMP. msc_mp_link có thể link OMP thẳng tới MMP.

msc_rev_link là cầu nối link giữa  OMP revision và MMP revision. OMP revision có thể link với MMP revision lẫn OMP revision (trường hợp temporary revision), msc_rev_link.type quyết định việc OMP revision link với MMP hay OMP revision.

Operator specific taskcard sẽ không link đến Task/ Task item nào cả.

msc_mp_link có thể link thẳng MMP (msc_maintenance_program) qua msc_mp_link mml. mml.mpno_i_requirement = msc_maintenance_program. mpno_i

### SQL

Task card trong OMP revision (giống trong APN 1934)

SELECT

op.mpno omp, opr.revision_no omp_rev_no, date '1971-12-31' + opr.revision_date omp_rev_date, opr.revision_status omp_rev_status,

mp.mpno mmp, mpi.issue_no mmp_issue_no, mpr.revision_no mmp_rev_no,

rtl.req_linkno_i taskcard_rev_uid , rtl.taskcardno taskcard_number, rlh.title taskcard_identifier, rtl.revision_no taskcard_rev_no,

tsr.taskcard_verno_i  task_rev_uid, tsk.taskcardno task_number,  tsr.revision_no AS task_rev_no

FROM msc_maintenance_program op

JOIN msc_mp_link mml ON  op.mpno_i = mml.mpno_i_operator

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_rev_link rvl ON opr.op_revisionno_i = rvl.revisionno_i_operator

JOIN msc_mp_revision mpr ON rvl.type = 'MP' AND rvl.revisionno_i_requirement = mpr.revisionno_i

JOIN msc_mp_issue mpi ON mpr.issueno_i = mpi.issueno_i

JOIN msc_maintenance_program mp ON mpi.mpno_i = mp.mpno_i

JOIN msc_operator_rev_req orr ON opr.op_revisionno_i = orr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON orr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

``sql
LEFT JOIN msc_taskcard_version tsr ON rtl.taskcard_verno_i_mri = tsr.taskcard_verno_i
`

``sql
LEFT JOIN msc_taskcard tsk ON tsr.taskcardno_i = tsk.taskcardno_i
`

``sql
WHERE op.mpno = 'TMN-HVN' AND opr.revision_no = '03'
`

ORDER BY omp, omp_rev_no, taskcard_number, taskcard_identifier

Task card trong OMP revision (dạng rút gọn)

``sql
SELECT op.mpno  || ' (' || opr.revision_no || ')' omp, op.operated_by,
`

rtl.req_linkno_i AS taskcard_rev_uid , rtl.taskcardno AS taskcard_number, rlh.title AS taskcard_identifier, rtl.revision_no AS taskcard_rev_no

FROM msc_maintenance_program op

JOIN msc_mp_link mml ON  op.mpno_i = mml.mpno_i_operator

JOIN msc_operator_revision opr ON mml.mp_linkno_i  = opr.mp_linkno_i

JOIN msc_operator_rev_req tsr ON opr.op_revisionno_i = tsr.op_revisionno_i

JOIN msc_requirement_tc_link rtl ON tsr.req_linkno_i = rtl.req_linkno_i

JOIN msc_req_link_header rlh ON rtl.req_link_headerno_i = rlh.req_link_headerno_i

``sql
WHERE op.mpno = 'HVN-A320/A321' AND opr.revision_no = '23/00'
`

ORDER BY taskcard_number, taskcard_identifier

# JOBCARD vs WORKTEMPLATE REVISION OF REQUIREMENT/ CR

Job card thực chất cũng chỉ là một loại W/T

W/T Revision của Requirement được xác định trong phần 2.3 Worktemplate

Bản thân CR cũng chỉ là một loại W/T

Mỗi W/T Revision của Requirement/ CR có thể kết nối với nhiều Jobcard. Lưu ý là kết nối với Job card chứ không phải Job card revision.

### SQL

SELECT et.template_revisionno_i ,

wt.wtno_i, wt.template_number, wt.template_title, wt.template_type, wt.preparation, wt.parent_wtno_i

FROM event_template et

JOIN event_template_link etl ON et.template_revisionno_i = etl.template_revisionno_i

JOIN work_template wt ON etl.wtno_i  = wt.wtno_i AND wt.template_type = 'J'

JOIN event_template et2 ON wt.wtno_i = et2.wtno_i AND et2.revision_status = 1

``sql
WHERE et.template_revisionno_i IN (288296, 323802)
`

# CONFIGURATION

### Giải thích

event_effectivity thực chất là chứa một effectivity revision. Trong event_effectivity_link, một Effectivity link sẽ chỉ có duy nhất môt effectivity revision. Điều này là khác với cách quản lý revision ở W/T, T/REQ.

event_effectivity. revision_effectivityno_i chứa revision tiếp theo nên muốn tìm các effectivity revision khác nhau của một effectivity link chỉ còn cách dựa theo tham số này (lần ngược theo chuỗi) chứ không thể dựa vào event_effectivity_link.

### SQL

FP và P/N in list

``sql
SELECT cf.name, fph.code, crp.part_number, eel.effectivityno_i eff_rev_uid, crl.conf_config_ruleno_i,
`

crr.conf_config_rule_revno_i PN_list_rev_uid, revision_number PN_list_rev_no, eff.status, crr.status, crp.status

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

JOIN conf_fp fp ON fph.conf_fp_headerno_i = fp.conf_fp_headerno_i

JOIN event_effectivity_link eel ON fp.conf_fpno_i = eel.event_key AND eel.event_type = 'ACLOCID'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i AND eff.status = 0

JOIN conf_config_rule crl ON eel.effectivity_linkno_i = crl.event_key AND crl.event_type = 'EFL'

JOIN conf_config_rule_rev crr ON crl.conf_config_ruleno_i = crr.conf_config_ruleno_i AND  crr.status = 1

JOIN conf_config_rule_pn crp ON crr.conf_config_rule_revno_i = crp.conf_config_rule_revno_i  AND crp.status = 0

``sql
where cf.name = 'B787' AND fph.code = 'M787000771'
`

So sánh sơ bộ 2 cấu hình

``sql
SELECT A0.FP, A1.FP fp1, A1.FP_name1, A1.PN_list1, A2.FP fp2, A2.FP_name2, A2.PN_list2
`

FROM

(SELECT 'A350' as cfname, fph.code as FP

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

WHERE cf.name = 'A350-1'

UNION

SELECT 'A350' as cfname, fph.code as FP

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

WHERE cf.name = 'A350-2') as A0

LEFT JOIN

``sql
(SELECT cf.name as cfname, fph.code FP, fph.description FP_name1, STRING_AGG(DISTINCT crp.part_number, ', ' ORDER BY crp.part_number) PN_list1
`

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

JOIN conf_fp fp ON fph.conf_fp_headerno_i = fp.conf_fp_headerno_i

JOIN event_effectivity_link eel ON fp.conf_fpno_i = eel.event_key AND eel.event_type = 'ACLOCID'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i AND eff.status = 0

JOIN conf_config_rule crl ON eel.effectivity_linkno_i = crl.event_key AND crl.event_type = 'EFL'

JOIN conf_config_rule_rev crr ON crl.conf_config_ruleno_i = crr.conf_config_ruleno_i AND  crr.status = 1

JOIN conf_config_rule_pn crp ON crr.conf_config_rule_revno_i = crp.conf_config_rule_revno_i  AND crp.status = 0

WHERE cf.name = 'A350-1'

GROUP BY cfname, FP, FP_name1) as A1 on A0.FP = A1.FP

LEFT JOIN

``sql
(SELECT cf.name as cfname, fph.code FP, fph.description FP_name2, STRING_AGG(DISTINCT crp.part_number, ', ' ORDER BY crp.part_number) PN_list2
`

FROM conf_config cf

JOIN conf_fp_header fph ON cf.conf_configno_i = fph.conf_configno_i

JOIN conf_fp fp ON fph.conf_fp_headerno_i = fp.conf_fp_headerno_i

JOIN event_effectivity_link eel ON fp.conf_fpno_i = eel.event_key AND eel.event_type = 'ACLOCID'

JOIN event_effectivity eff ON eel.effectivityno_i = eff.effectivityno_i AND eff.status = 0

JOIN conf_config_rule crl ON eel.effectivity_linkno_i = crl.event_key AND crl.event_type = 'EFL'

JOIN conf_config_rule_rev crr ON crl.conf_config_ruleno_i = crr.conf_config_ruleno_i AND  crr.status = 1

JOIN conf_config_rule_pn crp ON crr.conf_config_rule_revno_i = crp.conf_config_rule_revno_i  AND crp.status = 0

WHERE cf.name = 'A350-2'

GROUP BY cfname, FP, FP_name2) as A2 on A0.FP = A2.FP

### CONFIGURATION AND ROTABLE

Trạng thái của Thiết bị trên tàu bay (rotables. ac_registr IS NOT NULL) phụ thuộc vào rotables. locid_pk và rotables. location

| Trạng thái rotables | rotables. locid_pk | rotables. location | Ghi chú |

| --- | --- | --- | --- |

| Được assign vào FP | Primary key (ID) của FP (number >0) | Tên của FP |  |

| Đang ở A/C position | Primary key (ID) của A/C position (number <0) | Tên của A/C position |  |

| Không được assign vào FP và cũng không ở A/C position | Để trống | Để trống |  |

| Được assign vào FP nhưng sau đó Configuration bị de-assign và ;<br>Hệ thống KHÔNG tồn tại A/C position có tên trùng với FP | Để trống | Để trống |  |

| Được assign vào FP nhưng sau đó Configuration bị deassign và ;<br>Hệ thống CÓ A/C position có tên trùng với FP | Primary key (ID) của A/C position (number <0) | Tên của A/C position | Trong trường hợp này thì A/C Position cũng là tên của FP mà Rotable được assign trước khi Configuration được de-assign. |

# COUNTER

### Khái niệm

Master: always the lead counter value and can have a Child Counter link to it. C, H là master counter

``sql
Child: inherits its values from the master counter it is linked to. Manual readouts cannot be performed. Example: C, H của rotable là chid master. It inherit C, H of aircraft.
`

Standalone: only have its owner counter value. It will not inherit any counter and no counter link to it.  They cannot act as a master or a child counter. Example: Calendar

### Giải thích

counter.ref_key và counter.ref_type được sử dụng để liên kết đến đối tượng (reference) có counter cần theo dõi, reference phổ biến trong trường hợp này là máy bay và thiết bị (rotable).

| Reference | counter.ref_type | counter.ref_key = id of aircraft/ rotables | Note |

| --- | --- | --- | --- |

| Aircraft | AC_INT | aircraft.aircraftno_i |  |

| Rotables | RO | rotables.psn |  |

Counter có 3 loại là Master, Child và Standalone. Việc lấy dữ liệu của loại Master và Standalone là khá đơn giản nhưng việc lấy counter loại Child là khá phức tạp vì nếu Reference đang được lắp trên Master Reference thì phải kết hợp counter tại thời điểm install của bản thân Reference (1) cùng counter hiện tại của Master  reference (2) lẫn counter của Master  reference tại thời điểm install Reference lên Master Reference (3) thì mới tính được current counter cho Reference (4) với công thức (4) = (1) + (2) – (3).

### SQL

Current counter của máy bay (tất cả đều là loại Master hoặc Standalone)

``sql
SELECT ac.ac_registr, ctd.code, ctd.name, ctd.display_unit, cnt. display_value, cnt.life_value,
`

readout_ref_key, readout_ref_type, date '1971-12-31' + cnt. readout_date readout_date, cnt.readout_time,  cnt.master_counterno_i

FROM aircraft ac

``sql
LEFT JOIN counter cnt ON ac.aircraftno_i = cnt.ref_key AND cnt.ref_type = 'AC_INT'
`

``sql
LEFT JOIN counter_template ctt ON cnt.counter_templateno_i = ctt.counter_templateno_i
`

``sql
LEFT JOIN counter_definition ctd ON ctt.counter_defno_i = ctd.counter_defno_i
`

WHERE ac.ac_registr = 'A323'

ORDER BY ac_registr, ctd.code

Current Counter (chỉ với loại Master/ Standalone) của thiết bị

``sql
SELECT ro.partno, ro.serialno, ro.location position, loc. location, loc.station, loc.store, loc.owner,
`

ctd.code, ctd.name, ctd.display_unit, cnt. display_value, cnt.life_value,

readout_ref_key, readout_ref_type, date '1971-12-31' + cnt. readout_date readout_date, cnt.readout_time,  cnt.master_counterno_i

FROM rotables ro

``sql
LEFT JOIN location loc ON ro.locationno_i = loc. locationno_i
`

``sql
LEFT JOIN counter cnt ON ro.psn = cnt.ref_key AND cnt.ref_type = 'RO'
`

``sql
LEFT JOIN counter_template ctt ON cnt.counter_templateno_i = ctt.counter_templateno_i
`

``sql
LEFT JOIN counter_definition ctd ON ctt.counter_defno_i = ctd.counter_defno_i
`

WHERE ro.partno = '2758'

ORDER BY  ro.partno, ro.serialno, ctd.code

# ROTABLES

### Giải thích

conf_fp_1 vẫn là bảng conf_fp_1

location.location_type  gồm các giá trị sau

| location_type | station | store | location | Note |

| --- | --- | --- | --- | --- |

| -1 |  |  | AIRCRAFT | Rotable không có higher assy và đang nằm trên máy bay |

| -9 |  |  | TREE | Rotables có higher assy (không quan tâm đến việc higher assy đó đang ở trạng thái nào) |

| Others | XYZ | ABC | 123456 |  |

Rotables nếu đang lắp trên máy bay  có

hoặc FP nếu được assign vào FP của A/C configuration (và vì thế dĩ nhiên sẽ không có higher assy)

hoặc A/C position

(điều này nghĩa là không bao giờ không có cả A/C FP lẫn A/C position)

Rotables có higher assy  thì có

Hoặc FP của Assy configuration nếu Higher assy được assign vào một Assy configuration và Rotable được assign vào một FP của Assy configuration.

Hoặc Tree position hoặc không có assy FP lẫn Tree possion

### SQL

Rotable profile

``sql
SELECT rts.psn, rts.partno, rts.serialno, rts.condition, rcf.name assigned_cf_name, rts.ac_registr,
`

rts.partnonew assy_pn, rts.serialnonew assy_sn, rts.location loc,

rts.locid_pk, afph.code fp, acf.name cf_name, ap.position ac_posion,

rts.assembly_locid_pk, cfph.code assy_fp, ccf.name assy_cf_name, tp.code tree_position,

loc.locationno_i, loc.location_type, loc.station, loc.store, loc.location

FROM rotables rts

``sql
LEFT JOIN conf_config rcf ON rts.config_id = rcf.conf_configno_i
`

``sql
LEFT JOIN conf_fp afp ON rts.locid_pk = afp.conf_fpno_i
`

``sql
LEFT JOIN conf_fp_header afph ON afp.conf_fp_headerno_i = afph.conf_fp_headerno_i
`

``sql
LEFT JOIN conf_config acf ON afph.conf_configno_i = acf.conf_configno_i
`

``sql
LEFT JOIN position ap ON rts.locid_pk = ap.locid_pk
`

``sql
LEFT JOIN conf_fp cfp ON rts.assembly_locid_pk = cfp.conf_fpno_i
`

``sql
LEFT JOIN conf_fp_header cfph ON cfp.conf_fp_headerno_i = cfph.conf_fp_headerno_i
`

``sql
LEFT JOIN conf_config ccf ON cfph.conf_configno_i = ccf.conf_configno_i
`

``sql
LEFT JOIN tree_position tp ON rts.assembly_locid_pk = tp.locid_pk
`

``sql
LEFT JOIN location loc ON rts.locationno_i = loc.locationno_i
`

``sql
WHERE rts.partno = '201590900' --AND rts.serialno = '11JDT04212'
`

--WHERE rts.partno = 'TRENTXWB-84'

--WHERE rts.serialno ='LENCBH0226'

Actual rotable tree (root to leaf)

SELECT temp_source.* FROM

(WITH RECURSIVE temp_table AS

``sql
(SELECT   rts.partno , rts.serialno, rts.partnonew higher_pn, rts.serialnonew higher_sn,  rts.partno top_pn , rts.serialno top_sn  , 1 AS  top_bottom_level
`

FROM rotables  rts

``sql
WHERE rts.partnonew ='' AND rts.serialnonew = ''
`

AND rts.partno =  'D23757500-11' AND rts.serialno  = '13B17729'

UNION

``sql
SELECT  rts.partno, rts.serialno, rts.partnonew, rts.serialnonew, tmp.top_pn,  tmp.top_sn, tmp.top_bottom_level + 1
`

FROM  temp_table tmp

JOIN rotables rts ON tmp.partno = rts.partnonew  AND tmp.serialno = rts.serialnonew

)

SELECT temp_table.* FROM temp_table

) temp_source

Actual rotable tree (leaf to root)

``sql
SELECT temp_source.partno, temp_source.serialno , temp_source.partnonew higher_pn, temp_source.serialnonew higher_sn,
`

temp_source.bottom_pn , temp_source.bottom_sn, temp_source.bottom_top_level

FROM

(WITH RECURSIVE temp_table AS

``sql
(SELECT    rts.partno , rts.serialno , rts.partnonew, rts.serialnonew, rts.partno bottom_pn , rts.serialno bottom_sn, 1 AS  bottom_top_level
`

FROM rotables  rts

``sql
WHERE rts.partnonew <> '' AND rts.serialnonew <> ''
`

AND rts.partno = 'D66680' AND rts.serialno = '12MDC08840'

UNION

``sql
SELECT  rts.partno, rts.serialno,  rts.partnonew, rts.serialnonew , tmp.bottom_pn,  tmp.bottom_sn, tmp.bottom_top_level + 1
`

FROM  temp_table tmp

JOIN rotables rts ON tmp.partnonew = rts.partno  AND tmp.serialnonew = rts.serialno

)

SELECT temp_table.* FROM temp_table

) temp_source

# SOFTWARE

### Giải thích

Khi tạo một SW definition từ APN 2618 thì sw_basic_definition và sw_basic_def_media_type được tạo ra

Khi tạo một Location từ APN 2618 thì sw_location được tạo ra. Trong sw_location thì tùy thuộc vào storage type mà có thể xác định thêm thông tin chi tiết về storage

| Storage type | Storage type detail | Reference Table | Note |

| --- | --- | --- | --- |

| Onboard | aircraftno_i | aircraft.aircraftno_i |  |

| USB | partno |  | P/N của USB không phải là P/N vật lý (hardware) của USB mà là P/N khi USB có chứa SW cần install. Việc available của SW copy phụ thuộc vào tính sẵn có của P/N đã đề cập. |

| Data loader | psn | rotable.psn |  |

| Store | locationno_i | location. locationno_i | Station/ Store/ Location |

Khi tạo một SW copy cho một SW definition từ APN 2618 thì sw_copy được tạo. Lưu ý là nếu tạo xong location mà dùng tiếp chức năng manage media set thì sw_copy cũng sẽ được tạo ra.

Khi làm SW booking thì sw_rotable sẽ được tạo ra. SW booking có thể làm cho máy bay hoặc Rotable (sw_rotable.inst_type/ sw_rotable.inst_key)

| SW được install vào | sw_rotables. inst_key | sw_rotables. inst_type | Ghi chú |

| --- | --- | --- | --- |

| Aircraft | aircraft.aircraftno_i | AC |  |

| Rotable | rotables.psn | RO |  |

Các tháo lắp sẽ được ghi vào sw_rotable_history như là lịch sử

### SQL

``sql
SELECT swdf.sw_number, swlc.sw_location, swrt.inst_type, null partno, null serialno, ac.ac_registr, cf.name, fph.code,
`

to_char(date '1971-12-31' + swrt.date_inst, 'dd.mm.yyyy') inst_date, swrt.user_sign, swrt.remarks,

swrt.sw_installationno_i, swrt.sw_copyno_i, swrt.inst_key, swrt.locid_pk,  swrt.event_perfno_i, swrt.sw_historyno_i

FROM sw_rotable swrt

JOIN aircraft ac ON swrt.inst_key = ac.aircraftno_i AND swrt.inst_type = 'AC'

JOIN conf_fp fp ON swrt.locid_pk = fp.conf_fpno_i

JOIN conf_fp_header fph ON fp.conf_fp_headerno_i = fph.conf_fp_headerno_i

JOIN conf_config cf ON fph.conf_configno_i = cf.conf_configno_i

JOIN sw_copy swcp ON swrt.sw_copyno_i = swcp.sw_copyno_i

JOIN sw_basic_definition swdf ON swcp.sw_basic_definitionno_i = swdf.sw_basic_definitionno_i

``sql
LEFT JOIN sw_location swlc ON swcp.sw_locationno_i = swlc.sw_locationno_i
`

``sql
WHERE ac.ac_registr IN ('A886', 'A887', 'A888', 'A889')
`

ORDER BY swrt.sw_installationno_i

# PART REPLACEMENT EVENT

Đây là một loại Event đặc biệt, được sinh ra nhằm tối ưu việc quản lý/ triển khai các Part requirement và Document dạng Replacement required hay còn gọi là Off-wing requirement (nghĩa là các Part requirement và Document được thực hiện ở Shop, MRO chỉ tháo thiết bị xuống khỏi máy bay để gửi đi Shop thực hiện bảo dưỡng off-wing).

Một replacement event cho một thiết bị con không phải là LRU sẽ được quản lý bằng replacement event của next higher assembly. Một event dạng này có thể liên kết với một hoặc nhiều Part requirement và Document dạng “replacement required”

Với các event của Part requirement và Document dạng Replacement required đang pending, replacement event sẽ được chỉ ra trong forecast. removal_event_perfno_i.

Các replacement event (WO) sẽ chứa các link đến các event Part requirement và Document dạng “replacement required” ở phần Reference and Links của WO. Người dùng có xóa các link loại này thì AMOS cũng sẽ tạo các link mới giống như cũ.

Trong forecast, chỉ có Part requirement và Document dạng Replacement required có hạn chuyển đổi sang ngày gần nhất mới là pending event, các event hạn sau đó đều là future event.

### SQL

Part requirement và Document dạng “replacement required” event của một replacement event

SELECT

wh.event_perfno_i  removal_event_perfno_i, wh.comp_partno removal_pn, wh.comp_serialno removal_sn, wh.event_type,

wh2.event_perfno_i original_event_perfno_i, wh2.comp_partno, wh2.comp_serialno,  wh2.event_type org_event_type,

FROM wo_header wh

JOIN db_link dbl ON dbl.source_type = 'WO' AND CAST(wh.event_perfno_i AS VARCHAR) = dbl.source_pk AND dbl.link_type = 'I' AND dbl.destination_type = 'ME'

JOIN wo_header wh2 ON dbl.destination_key = CAST(wh2.event_perfno_i AS VARCHAR) AND wh2.event_type IN ('R', 'D')

``sql
WHERE wh.event_type = 'V' --AND wh.event_perfno_i IN (7402932,7135144, 7622550)
`

ORDER BY removal_event_perfno_i

Xây dựng tree Replacement event -> Part requirement và Document dạng “replacement required” event (chỉ với event trong forecast)

SELECT frc2.ac_registr,

frc2.removal_event_perfno_i, rot.partno removal_pn, rot.serialno removal_sn, frc.event_display replacement_event,

frc2.event_perfno_i original_event_perfno_i, rot2.partno, rot2.serialno, frc2.requirement, frc2.event_display original_event

FROM forecast frc2

``sql
LEFT JOIN forecast frc ON frc2.removal_event_perfno_i = frc.event_perfno_i
`

``sql
LEFT JOIN rotables rot ON frc2.removal_psn = rot.psn
`

``sql
LEFT JOIN rotables rot2 ON frc2.psn = rot2.psn
`

``sql
WHERE 	frc2.removal_event_perfno_i IS NOT NULL
`

AND	frc2.removal_event_perfno_i <> frc2.event_perfno_i

-- AND frc2.ac_registr = 'A357'

ORDER BY frc2.ac_registr, removal_event_perfno_i

# WORK PACKAGE

### Khái niệm

Các event được assign vào wp ở bước đầu tiên sẽ là các event trong forecast. Hầu như các event trong forecast sẽ được assign vào wp cũng sẽ là các executable event ngoại trừ các Non-line Check type.

Khi workpack được Collect Event, các event được assign đến Non-line check type sẽ collect vào wp. Non-line check type và các taskcard trong check sẽ tạo nên một chain trong đó check sẽ là parent, taskcard là child. Căn cứ để tạo nên chain là các Requirement Link.

Chỉ có các executable event mới có thể được gán sequence.

### Các bảng dữ liệu chủ yếu

### wp_header

chứa các thông tin chung của wp

### wp_assignment

chứa các event/ finding hiện đang ở trong wp. Một event/ finding sau khi xuất hiện trong wp_assignment nếu bị deassigned, Deferred hoặc Not performed thì sẽ bị xóa khỏi wp_assignment. Một event chỉ xuất hiện trong wp_assignment nhiều nhất là 1 lần. Event/ finding được assign vào wp một cách tự động (chẳng hạn task card của một internal check event khi event được assign vào wp) hoặc thủ công.

| Neither Deferred nor  Not performed | Deassigned | Deferred | Not performed | Deassigned/ Deferred/ Not performed and after that re-assigned to mentioned wp |

| --- | --- | --- | --- | --- |

| Recorded in<br>wp_assignment | Removed from <br>wp_assignment | Removed from <br>wp_assignment | Removed from <br>wp_assignment | Recorded in wp_assignment |

### wp_content

chứa các event là finding, các event/ finding bị Deferred, event bị Not performed và có thể là event/ finding sau khi bị Deferred, bị Not performed nhưng lại được assign vào wp. Với mỗi wp thì một event chỉ xuất hiện trong bảng này một lần và chứa thông tin ở thao tác cuối cùng. Các record không bao giờ bị delete.

Record chứa finding được nhận biết qua wp_content.finding (Y/N). event/ finding được defer thì wp_content. event_transferno_i is not null.

|  | Neither Deferred nor Not performed | Deferred | Not performed | Deferred/ Not performed and after that re-assigned to mentioned wp |

| --- | --- | --- | --- | --- |

| Finding | finding = 'Y' AND<br>(event_status IS NULL or NOT IN ('D', 'N')) | finding = 'Y' AND<br>event_status = 'D' |  | finding = 'Y' AND<br>(event_status IS NULL or NOT IN ('D', 'N')) |

| Non finding |  | finding = 'N' AND<br>event_status = 'D' | finding = 'N' AND<br>event_status = 'N' | finding = 'N' AND<br>(event_status IS NULL or NOT IN ('D', 'N')) |

### wp_history

Ghi nhận tất cả các action liên quan đến wp lẫn các event có liên quan đến wp. Do wp_assignment không chứa Event name (tóm tắt nguồn gốc của event) của event trong khi wp_history lại có chưa nên nếu muốn lấy Event_name của các event hiện đang ở workpack thì phải lọc các action là assign rồi lấy cái cuối cùng

| Object | event_perfno_i | wp_history.action_type |

| --- | --- | --- |

| event | > 0 | A: asssign |

| event | > 0 | D: deassign |

| event | > 0 | P: print |

| wp | = 0 | H: hand over to production |

| wp | = 0 | U: undo hand over to production |

| wp | = 0 | R: update work template revision |

| wp | = 0 | E: export |

| wp | = 0 | X: export results |

### wo_event_chain

Dùng để xác định các chain trong event của wp, chẳng hạn non-line check type (parent) và các taskcard (child).

### event_finding

Dùng để xác định finding, source và parent. Finding xuất hiện duy nhất một lần trong bảng và luôn có source

headerno_i, header_type, primkey: source của finding

``sql
reference_event_perfno_i: The parent event_perfno_i of the workorder/event where the finding was created from.
`

Trường hợp parent để trống thì parent = source

Finding có thể có SOURCE và PARENT trong Reference and Link nhưng nó chỉ là bản copy dữ liệu chứ không có liên kết chặt chẽ.

### SQL

Event hiện đang trong wp = Pending + Closed tab of main tab Production

``sql
SELECT wph.wpno, wph.description, wph.ac_registr,
`

wh.event_perfno_i, wpc.is_finding,wh.event_type, wh.state, workorderno_display as wo_no,

wpa.automatic  Is_auto_assign, wpsq.seqno_prefix_i || '.' || wpsq.seqno seq,  wpsq.seqno_prefix_i k_1, wpsq.seqno  k_2

FROM wp_header wph

JOIN wp_assignment wpa ON wph.wpno_i = wpa.wpno_i

JOIN wo_header wh ON wpa.event_perfno_i = wh.event_perfno_i

``sql
LEFT JOIN wp_content wpc ON wph.wpno_i = wpc.wpno_i AND wpa.event_perfno_i = wpc.event_perfno_i
`

``sql
LEFT JOIN wp_sequence wpsq ON wph.wpno_i = wpsq.wpno_i AND wpa.event_perfno_i = wpsq.event_perfno_i
`

WHERE wph.wpno = 'A323-TEST'

ORDER BY k_1, k_2

Event name, event type của những event đã từng được assign vào workpack

``sql
SELECT A2.wpno_i, A2.event_perfno_i, A2.event_name, A2.event_type,
`

CASE

WHEN A2.event_type = 'JC' THEN 'Jobcard'

WHEN A2.event_type = 'CD' THEN 'Customer Requirement - Document'

WHEN A2.event_type = 'CC' THEN 'Customer Requirement - Check'

WHEN A2.event_type = 'CT' THEN 'Customer Requirement - Task'

WHEN A2.event_type = 'CP' THEN 'Customer Requirement - Part'

WHEN A2.event_type = 'SH' THEN 'Shopcard'

WHEN A2.event_type = 'CO' THEN 'Customer Requirement Component'

WHEN A2.event_type = 'D' THEN 'Document'

WHEN A2.event_type = 'R' THEN 'Rotable Requirement'

WHEN A2.event_type = 'C' THEN 'Check'

WHEN A2.event_type = 'T' THEN 'Block Taskcard'

WHEN A2.event_type = 'Q' THEN 'SRT/ODT'

WHEN A2.event_type = 'V' THEN 'Replacement Event'

WHEN A2.event_type = 'E' THEN 'Change Order'

WHEN A2.event_type = 'O' THEN 'Event Tracking WO'

WHEN A2.event_type = 'I' THEN 'Import WO'

WHEN A2.event_type = 'P' THEN 'Panel Workorder'

WHEN A2.event_type = 'J' THEN 'JIC Workorder'

WHEN A2.event_type = 'W' THEN 'Finding WO'

WHEN A2.event_type = 'SV' THEN 'Shop Visit WO'

WHEN A2.event_type = 'SC' THEN 'Sim. Complaint WO'

WHEN A2.event_type = 'JP' THEN 'Panel Jobcard'

WHEN A2.event_type = 'P' THEN 'PIREP'

WHEN A2.event_type = 'C' THEN 'CABIN REP'

WHEN A2.event_type = 'M' THEN 'MAREP'

WHEN A2.event_type = 'S' THEN 'Scheduled WO'

ELSE A2.event_type

END evnt_type_txt

FROM

``sql
(SELECT wpno_i, event_perfno_i, event_name, event_type, ROW_NUMBER() OVER (PARTITION BY wpno_i, event_perfno_i ORDER BY action_date DESC, action_time DESC) as i_number
`

FROM wp_history

``sql
WHERE action_type = 'A' AND wpno_i IN (1085866, 339074)) AS A2
`

WHERE A2.i_number = 1

List of finding for an event

SELECT

CASE

WHEN evf.reference_event_perfno_i  IS NULL THEN evf.primkey

ELSE evf.reference_event_perfno_i

END parent_event,

STRING_AGG (CAST (evf.event_perfno_i AS TEXT), ', ' ORDER BY evf.event_perfno_i) finding_list,

COUNT(evf.event_perfno_i) number_of_finding

FROM wp_header wph

JOIN wp_content wpc ON wph.wpno_i = wpc.wpno_i

JOIN event_finding evf ON wpc.event_perfno_i = evf.event_perfno_i AND evf.type = 'WO'

``sql
WHERE wpc.is_finding = 'Y' AND wph.wpno = 'A872-190825-CHK-Y06'
`

GROUP BY

CASE

WHEN evf.reference_event_perfno_i  IS NULL THEN evf.primkey

ELSE evf.reference_event_perfno_i

END

# FLIGHT LEG AND LOG

### Khái niệm

Leg mang tính hành trình của máy bay.

Log mang tính nhật ký kỹ thuật. Có 2 loại log là

- Normal log: có liên kết với leg, có phát sinh counter của máy bay

- Non operational log: không nối đến leg, không làm phát sinh counter của máy bay.

Có sự khác nhau trong việc tạo dữ liệu từ người dùng khi máy bay có OPS import và máy bay không OPS import.

Máy bay OPS Import: thì leg (ac_utilization/ leg_additional) được tạo trước rồi người dùng từ leg mới generate log,

Máy bay không OPS Import: thì log được khởi tạo và việc tạo leg là một công đoạn trong quá trình hoàn thiện leg.

### Các bảng dữ liệu chủ yếu

### fl2_header

Chứa thông tin header của log, gần như không chứa thông tin tương minh gì ngoài log number, có 2 loại:

- Normal log: có liên kết với leg có phát sinh counter của máy bay (ac_utilization), Một log có thể có một hoặc nhiều leg. Mối liên hệ giữa log-leg lại được bố trí ở fl2_leg. Các thông tin của loại này gần như nằm ở ac_utilization và leg_additional

- Non operational log: không làm phát sinh counter của máy bay.

### fl2_leg

Chứa thông tin quyết định log là normal (fl2_leg.legno_i IS NOT NULL) hay non operational (fl2_leg.legno_i IS NULL).

Với normal log:  bảng này gần như không chứa thông tin tường minh và được xem là cầu nối log – leg có phát sinh counter máy bay.

Với non-operational log: thì bảng này lưu giữ máy bay, thời gian, sân bay mà tại đó nhật ký (log) được ghi nhận.

Mặc dù có tên là leg  nhưng fl2_leg kết hợp với fl2_header chứa thông tin của log với trường hợp log là non-operational. Tracking data của log là tracking data của fl2_header và fl2_leg.

### ac_utilization

Chứa các thông tin chi tiết của leg có làm phát sinh counter của máy bay nhưng riêng thông tin về block date/ time lại ở leg_additional. Bảng này lưu gần hết các thông tin liên quan couter của máy bay từ thời điểm take-off, landing , FH, CY đến TAH, TAC.

Trong bảng này validity chính là arrival_date (landing date of leg) để kết hợp với arrival_time để ghi nhận landing.

### leg_additional

Chứa các thông tin bổ sung cho ac_utilisation, tồn tại 1:1 với ac_utilisation. Nó chỉ chứa Chock-On/ Chock-Off và BH của các leg

### fl2_xxxxx

Chứ thông tin chi tiết của log

### fl2_xxxxx

Chứ thông tin chi tiết của leg

### fl2_etlb

Chứ thông tin chi tiết của electronic tech log, dùng để tiếp nhận từ hệ thống techlog điện tử qua giao tiếp với AMOS

### SQL

Lấy dữ liệu chặng bay (leg)

SELECT

ac.ac_registr ac, ac.ac_typ, ac.operator,

au.leg_number, au.fn_suffix, au.service_type type,

au.departure, au.arrival,

date '1971-12-31' + flga.off_block_date off_date,

trim(to_char(floor(flga.off_block_time/60),'00')) || ':' || trim(to_char(mod(flga.off_block_time,60),'00')) off_time,

date '1971-12-31' + au.departure_date dep_date,

trim(to_char(floor(au.departure_time/60),'00')) || ':' || trim(to_char(mod(au.departure_time,60),'00')) dep_time,

date '1971-12-31' + au.validity arr_date,

trim(to_char(floor(au.arrival_time/60),'00')) || ':' || trim(to_char(mod(au.arrival_time,60),'00')) arr_time,

date '1971-12-31' + flga.on_block_date on_date,

trim(to_char(floor(flga.on_block_time/60),'00')) || ':' || trim(to_char(mod(flga.on_block_time,60),'00')) on_time,

au.recno, au.daily_hours fh, au.daily_cycles cy, flga.block_hours bh,

au.tah,au.tac, 	au.status, au.null_leg_commited null_leg,

flga.remarks, au.legno_i

FROM ac_utilization au

``sql
LEFT JOIN leg_additional flga ON au.legno_i = flga.legno_i
`

``sql
LEFT JOIN aircraft ac ON au.ac_registr = ac.ac_registr
`

WHERE ac.ac_registr = 'A501'

AND (date '1971-12-31' + au.validity >= date '2025-07-29')

AND (date '1971-12-31' + au.validity <= date '2025-07-31')

AND flga.block_hours > 0

ORDER BY au.ac_registr,   au.validity,  au.recno NULLS FIRST

Lấy dữ liệu nhật ký kỹ thuật (log)

SELECT

flgh.flightlogno_i flightlog_id,

CASE

WHEN flgs.legno_i IS NULL THEN flgs.nopl_ac_register

ELSE au.ac_registr

END ac_reg,

CASE

WHEN flgs.legno_i IS NULL THEN date '1971-12-31' + flgs.nopl_date

ELSE date '1971-12-31' + au.departure_date

END ref_date,

CASE

WHEN flgs.legno_i IS NULL THEN trim(to_char(floor(flgs.nopl_time/60),'00')) || ':' || trim(to_char(mod(flgs.nopl_time,60),'00'))

ELSE trim(to_char(floor(au.departure_time/60),'00')) || ':' || trim(to_char(mod(au.departure_time,60),'00'))

END ref_time,

flgh.flightlog_no_prefix log_prefix, flgh.flightlog_no log_no,

au.legno_i flightleg_id,

au.leg_number, au.fn_suffix, au.service_type type,

au.departure, au.arrival,

date '1971-12-31' + flga.off_block_date off_date,

trim(to_char(floor(flga.off_block_time/60),'00')) || ':' || trim(to_char(mod(flga.off_block_time,60),'00')) off_time,

date '1971-12-31' + au.departure_date dep_date,

trim(to_char(floor(au.departure_time/60),'00')) || ':' || trim(to_char(mod(au.departure_time,60),'00')) dep_time,

date '1971-12-31' + au.validity arr_date,

trim(to_char(floor(au.arrival_time/60),'00')) || ':' || trim(to_char(mod(au.arrival_time,60),'00')) arr_time,

date '1971-12-31' + flga.on_block_date on_date,

trim(to_char(floor(flga.on_block_time/60),'00')) || ':' || trim(to_char(mod(flga.on_block_time,60),'00')) on_time,

au.recno, au.daily_hours fh, au.daily_cycles cy, flga.block_hours bh,

au.tah,au.tac, 	au.status, au.null_leg_commited null_leg,

flga.remarks

FROM fl2_header flgh

``sql
LEFT JOIN fl2_leg flgs ON flgh.flightlogno_i = flgs.flightlogno_i
`

``sql
LEFT JOIN ac_utilization au ON flgs.legno_i = au.legno_i
`

``sql
LEFT JOIN leg_additional flga ON au.legno_i = flga.legno_i
`

WHERE

CASE

WHEN flgs.legno_i IS NULL THEN flgs.nopl_ac_register

ELSE au.ac_registr

END  = 'XU350' AND

CASE

WHEN flgs.legno_i IS NULL THEN date '1971-12-31' + flgs.nopl_date

ELSE date '1971-12-31' + au.departure_date

END >= date '2025-07-01' AND

CASE

WHEN flgs.legno_i IS NULL THEN date '1971-12-31' + flgs.nopl_date

ELSE date '1971-12-31' + au.departure_date

END <= date '2025-08-01'

ORDER BY ac_reg, ref_date, ref_time

Dữ liệu leg-log

(Lưu ý khi quy tắc dữ liệu MỘT LEG liên kết với MỘT LOG không được đảm bảo thì câu lệnh dưới đầy có thể dẫn đến một số dữ liệu trùng lặp)

SELECT

ac.ac_registr ac, ac.ac_typ, ac.operator,

au.leg_number, au.fn_suffix, au.service_type type,

au.departure, au.arrival,

date '1971-12-31' + flga.off_block_date off_date,

trim(to_char(floor(flga.off_block_time/60),'00')) || ':' || trim(to_char(mod(flga.off_block_time,60),'00')) off_time,

date '1971-12-31' + au.departure_date dep_date,

trim(to_char(floor(au.departure_time/60),'00')) || ':' || trim(to_char(mod(au.departure_time,60),'00')) dep_time,

date '1971-12-31' + au.validity arr_date,

trim(to_char(floor(au.arrival_time/60),'00')) || ':' || trim(to_char(mod(au.arrival_time,60),'00')) arr_time,

date '1971-12-31' + flga.on_block_date on_date,

trim(to_char(floor(flga.on_block_time/60),'00')) || ':' || trim(to_char(mod(flga.on_block_time,60),'00')) on_time,

au.recno, au.daily_hours fh, au.daily_cycles cy, flga.block_hours bh,

au.tah,au.tac, 	au.status, au.null_leg_commited null_leg,

flga.remarks, au.legno_i,

flgs.fl_legno_i log_leg_link_id,

flgh.flightlogno_i flightlog_id, flgh.flightlog_no log_no

FROM ac_utilization au

``sql
LEFT JOIN leg_additional flga ON au.legno_i = flga.legno_i
`

``sql
LEFT JOIN aircraft ac ON au.ac_registr = ac.ac_registr
`

``sql
LEFT JOIN fl2_leg flgs ON au.legno_i = flgs.legno_i
`

``sql
LEFT JOIN fl2_header flgh ON flgs.flightlogno_i = flgh.flightlogno_i
`

WHERE ac.ac_registr = 'A501'

AND (date '1971-12-31' + au.validity >= date '2025-07-29')

AND (date '1971-12-31' + au.validity <= date '2025-07-31')

AND flga.block_hours > 0

ORDER BY au.ac_registr,   au.validity,  au.recno NULLS FIRST

# DEFERRED DEFECT

### SQL

``sql
SELECT wh.event_perfno_i, wh.hil,  wh.mel_code,
`

CASE

WHEN wh.type IN ('P', 'C', 'M') THEN

CASE

WHEN wh.mel_code = 'F' THEN 'ADD (NEF)'

WHEN wh.mel_code = 'L' THEN 'ADD (CDL)'

WHEN wh.mel_code IN ('A', 'B', 'C', 'D') THEN 'ADD (MEL)'

ELSE

CASE

WHEN wh.hil = 'Y' THEN 'ADD (DD)'

ELSE ''

END

END

ELSE ''

END is_line_add

FROM wo_header wh

# DOCUMENT SIGN-OFF TREE

### SQL

Danh sách các Sign-off document của một document (join các bảng)

SELECT

dh.docno_i,

STRING_AGG( DISTINCT

CASE

WHEN dh9.docno_i IS NULL THEN CONCAT(dh.doc_type, ' ', dh.docno, ' (rev ', dh.revision, ', ' , dh.issued_by , ')')

ELSE  CONCAT(dh9.doc_type, ' ', dh9.docno, ' (rev ', dh9.revision, ', ' , dh9.issued_by , ')')

END , ',' || chr(10) ) sign_off_doc

FROM doc_header dh

``sql
LEFT JOIN doc_signoff_tree dst ON dst.docno_i = dh.docno_i  and dst.ref_docno_i <> dh.docno_i
`

``sql
LEFT JOIN doc_header dh1 ON dh1.docno_i = dst.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst1 ON dst1.docno_i = dh1.docno_i
`

``sql
LEFT JOIN doc_header dh2 ON dh2.docno_i = dst1.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst2 ON dst2.docno_i = dh2.docno_i
`

``sql
LEFT JOIN doc_header dh3 ON dh3.docno_i = dst2.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst3 ON dst3.docno_i = dh3.docno_i
`

``sql
LEFT JOIN doc_header dh4 ON dh4.docno_i = dst3.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst4 ON dst4.docno_i = dh4.docno_i
`

``sql
LEFT JOIN doc_header dh5 ON dh5.docno_i = dst4.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst5 ON dst5.docno_i = dh5.docno_i
`

``sql
LEFT JOIN doc_header dh6 ON dh6.docno_i = dst5.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst6 ON dst6.docno_i = dh6.docno_i
`

``sql
LEFT JOIN doc_header dh7 ON dh7.docno_i = dst6.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst7 ON dst7.docno_i = dh7.docno_i
`

``sql
LEFT JOIN doc_header dh8 ON dh8.docno_i = dst7.ref_docno_i
`

``sql
LEFT JOIN doc_signoff_tree dst8 ON dst8.docno_i = dh8.docno_i
`

``sql
LEFT JOIN doc_header dh9 ON dh9.docno_i = dst8.ref_docno_i
`

WHERE dh.docno_i = 17187

GROUP BY dh.docno_i

Tree (topdown)

``sql
SELECT A3.my_docno_i docno_i, STRING_AGG(A3.my_signoff_tree, chr(10)  ORDER BY A3.my_signoff_tree)  signoff_tree_inv
`

FROM

(

SELECT

dt1.docno_i my_docno_i,

CASE WHEN dt2.docno_i IS NULL THEN '' ELSE '> ' || dc2.doc_type || ' ' || dc2.docno || ' (rev ' || dc2.revision || ', ' || dc2.issued_by || ') ' END ||

CASE WHEN dt3.docno_i IS NULL THEN '' ELSE '> ' || dc3.doc_type || ' ' || dc3.docno || ' (rev ' || dc3.revision || ', ' || dc3.issued_by || ') ' END ||

CASE WHEN dt4.docno_i IS NULL THEN '' ELSE '> ' || dc4.doc_type || ' ' || dc4.docno || ' (rev ' || dc4.revision || ', ' || dc4.issued_by || ') ' END ||

CASE WHEN dt5.docno_i IS NULL THEN '' ELSE '> ' || dc5.doc_type || ' ' || dc5.docno || ' (rev ' || dc5.revision || ', ' || dc5.issued_by || ') ' END ||

CASE WHEN dt6.docno_i IS NULL THEN '' ELSE '> ' || dc6.doc_type || ' ' || dc6.docno || ' (rev ' || dc6.revision || ', ' || dc6.issued_by || ') ' END ||

CASE WHEN dt7.docno_i IS NULL THEN '' ELSE '> ' || dc7.doc_type || ' ' || dc7.docno || ' (rev ' || dc7.revision || ', ' || dc7.issued_by || ') ' END ||

CASE WHEN dt8.docno_i IS NULL THEN '' ELSE '> ' || dc8.doc_type || ' ' || dc8.docno || ' (rev ' || dc8.revision || ', ' || dc8.issued_by || ') ' END ||

CASE WHEN dt9.docno_i IS NULL THEN '' ELSE '> ' || dc9.doc_type || ' ' || dc9.docno || ' (rev ' || dc9.revision || ', ' || dc9.issued_by || ') ' END

my_signoff_tree

FROM doc_signoff_tree dt1

``sql
LEFT JOIN doc_signoff_tree dt2 ON dt1.ref_docno_i = dt2.docno_i AND dt1.ref_docno_i <> dt1.docno_i
`

``sql
LEFT JOIN doc_header dc2 ON dt2.docno_i = dc2.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt3 ON dt2.ref_docno_i = dt3.docno_i AND dt2.ref_docno_i <> dt2.docno_i
`

``sql
LEFT JOIN doc_header dc3 ON dt3.docno_i = dc3.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt4 ON dt3.ref_docno_i = dt4.docno_i AND dt3.ref_docno_i <> dt3.docno_i
`

``sql
LEFT JOIN doc_header dc4 ON dt4.docno_i = dc4.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt5 ON dt4.ref_docno_i = dt5.docno_i AND dt4.ref_docno_i <> dt4.docno_i
`

``sql
LEFT JOIN doc_header dc5 ON dt5.docno_i = dc5.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt6 ON dt5.ref_docno_i = dt6.docno_i AND dt5.ref_docno_i <> dt5.docno_i
`

``sql
LEFT JOIN doc_header dc6 ON dt6.docno_i = dc6.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt7 ON dt6.ref_docno_i = dt7.docno_i AND dt6.ref_docno_i <> dt6.docno_i
`

``sql
LEFT JOIN doc_header dc7 ON dt7.docno_i = dc7.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt8 ON dt7.ref_docno_i = dt8.docno_i AND dt7.ref_docno_i <> dt7.docno_i
`

``sql
LEFT JOIN doc_header dc8 ON dt8.docno_i = dc8.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt9 ON dt8.ref_docno_i = dt9.docno_i AND dt8.ref_docno_i <> dt8.docno_i
`

``sql
LEFT JOIN doc_header dc9 ON dt9.docno_i = dc9.docno_i
`

WHERE dt1.docno_i <> dt1.ref_docno_i

) A3

WHERE A3.my_docno_i IN (28119, 48806)

GROUP BY A3.my_docno_i

--amos://DO.28119&:=;2023-25-15/AD  (Rev.: REV0 Issued by: AIB)

--amos://DO.48806&:=;2024-0129

Tree ngược (bottom up)

``sql
SELECT A3.my_docno_i docno_i, STRING_AGG(A3.my_signoff_tree, chr(10)  ORDER BY A3.my_signoff_tree)  signoff_tree_inv
`

FROM

(

SELECT

dt1.ref_docno_i my_docno_i,

'< ' || dc1.doc_type || ' ' || dc1.docno || ' (rev ' || dc1.revision || ', ' || dc1.issued_by || ') ' ||

CASE WHEN dt2.docno_i IS NULL THEN '' ELSE '< ' || dc2.doc_type || ' ' || dc2.docno || ' (rev ' || dc2.revision || ', ' || dc2.issued_by || ') ' END ||

CASE WHEN dt3.docno_i IS NULL THEN '' ELSE '< ' || dc3.doc_type || ' ' || dc3.docno || ' (rev ' || dc3.revision || ', ' || dc3.issued_by || ') ' END ||

CASE WHEN dt4.docno_i IS NULL THEN '' ELSE '< ' || dc4.doc_type || ' ' || dc4.docno || ' (rev ' || dc4.revision || ', ' || dc4.issued_by || ') ' END ||

CASE WHEN dt5.docno_i IS NULL THEN '' ELSE '< ' || dc5.doc_type || ' ' || dc5.docno || ' (rev ' || dc5.revision || ', ' || dc5.issued_by || ') ' END ||

CASE WHEN dt6.docno_i IS NULL THEN '' ELSE '< ' || dc6.doc_type || ' ' || dc6.docno || ' (rev ' || dc6.revision || ', ' || dc6.issued_by || ') ' END ||

CASE WHEN dt7.docno_i IS NULL THEN '' ELSE '< ' || dc7.doc_type || ' ' || dc7.docno || ' (rev ' || dc7.revision || ', ' || dc7.issued_by || ') ' END ||

CASE WHEN dt8.docno_i IS NULL THEN '' ELSE '< ' || dc8.doc_type || ' ' || dc8.docno || ' (rev ' || dc8.revision || ', ' || dc8.issued_by || ') ' END ||

CASE WHEN dt9.docno_i IS NULL THEN '' ELSE '< ' || dc9.doc_type || ' ' || dc9.docno || ' (rev ' || dc9.revision || ', ' || dc9.issued_by || ') ' END

my_signoff_tree

FROM doc_signoff_tree dt1

``sql
LEFT JOIN doc_header dc1 ON dt1.docno_i = dc1.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt2 ON dt1.docno_i = dt2.ref_docno_i AND dt2.ref_docno_i <> dt2.docno_i
`

``sql
LEFT JOIN doc_header dc2 ON dt2.docno_i = dc2.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt3 ON dt2.docno_i = dt3.ref_docno_i AND dt3.ref_docno_i <> dt3.docno_i
`

``sql
LEFT JOIN doc_header dc3 ON dt3.docno_i = dc3.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt4 ON dt3.docno_i = dt4.ref_docno_i AND dt4.ref_docno_i <> dt4.docno_i
`

``sql
LEFT JOIN doc_header dc4 ON dt4.docno_i = dc4.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt5 ON dt4.docno_i = dt5.ref_docno_i AND dt5.ref_docno_i <> dt5.docno_i
`

``sql
LEFT JOIN doc_header dc5 ON dt5.docno_i = dc5.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt6 ON dt5.docno_i = dt6.ref_docno_i AND dt6.ref_docno_i <> dt6.docno_i
`

``sql
LEFT JOIN doc_header dc6 ON dt6.docno_i = dc6.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt7 ON dt6.docno_i = dt7.ref_docno_i AND dt7.ref_docno_i <> dt7.docno_i
`

``sql
LEFT JOIN doc_header dc7 ON dt7.docno_i = dc7.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt8 ON dt7.docno_i = dt8.ref_docno_i AND dt8.ref_docno_i <> dt8.docno_i
`

``sql
LEFT JOIN doc_header dc8 ON dt8.docno_i = dc8.docno_i
`

``sql
LEFT JOIN doc_signoff_tree dt9 ON dt8.docno_i = dt9.ref_docno_i AND dt9.ref_docno_i <> dt9.docno_i
`

``sql
LEFT JOIN doc_header dc9 ON dt9.docno_i = dc9.docno_i
`

WHERE dt1.ref_docno_i <> dt1.docno_i

) A3

WHERE A3.my_docno_i IN (9165 , 55816)

GROUP BY A3.my_docno_i

--amos://DO.9165&:=;EO-2021-3214/EO*  (Rev.: 00 Issued by: AIB)

--amos://DO.55816&:=;EOD-ATR-53-11-0002-R00/EOD*  (Rev.: 00 Issued by: VAECO)

# ORDER AND RECEIVING

### Giải thích

Giữa od_detail và od_rec_detail thường có mối quan hệ MỘT – NHIỀU

### SQL

SELECT ordl.recdetailno_i, ordl.partno,

CASE

WHEN prt.mat_class = 'R' THEN ordl.serialno

ELSE ordl.batchno

END sn_batch_no,

prt.mat_class, ordl.qty,

CASE

WHEN ordl.expire_date  = 0 THEN ''

ELSE to_char(date '1971-12-31' + ordl.expire_date, 'd-Mon-yyyy')

END expire_date,

prt.description, ordl.certificate_company,

ordl.orderno, to_char(date '1971-12-31' + orh.del_date, 'd-Mon-yyyy') del_date,

ordl.created_by,

history.station,

history.store,

history.location,

orh.receivingno

from od_rec_header orh

``sql
LEFT JOIN od_rec_detail ordl ON orh.receivingno = ordl.receivingno
`

``sql
LEFT JOIN part prt ON ordl.partno = prt.partno
`

``sql
LEFT JOIN history ON ordl.recdetailno_i = history.recdetailno_i AND history.vm IN ('B1','B6', 'B7','B5','CI')
`

WHERE  ordl.recdetailno_i = 1157625

# PICKSLIP AND PICKING LIST

### Khái niệm

Luồng quy trình: Part request -> Pickslip (header and detail) -> Picking list (header and detail)

Khi tải pickslip vào APN 2612 thì picking list thì sẽ được tạo ra và có quá trình tự allocated.

Mỗi pickslip_detail có thể link một hoặc nhiều pickslip_booked (picking list detail) và ngược lại một pickslip_booked (picking list detail) có thể có link một hoặc nhiều pickslip_detail nên mối liên hệ 2 bảng  pickslip_detail và pickslip_booked là khá phức tạp nhưng thông thường mỗi pickslip detail link một hoặc nhiều pickslip booked.

### Giải thích

Pickslip_booked có thể được xem như là picking_list_detai.

Khởi nguồn là part_request_2.

pickslip_detail không có ID làm khóa như các bảng thông thường mà dùng tổ hợp pickslipno và recno làm khóa.

Pickslip item no hiện trên ứng dụng (AMOS APN 2612) chính ra là pickslip_booked.pickslipseqno_i

### SQL

``sql
SELECT DISTINCT 'PSLBKD' || ' ' || pslb.pickslipseqno_i pickslipseqno_i,
`

pslb.partno, pslb.serialno, pslb.batchno,

CASE

WHEN prt.mat_class = 'R' THEN pslb.serialno

ELSE pslb.batchno

END sn_batch_no,

prt.mat_class, pslb.qty_booked,

CASE

WHEN pslb.expire_date  = 0 THEN ''

ELSE to_char(date '1971-12-31' + pslb.expire_date, 'd-Mon-yyyy')

END expire_date,

prt.description, pslb.pickslipno,

hs.event_perfno_i, wph.wpno, woh.ac_registr,

pslb.station, pslb.store, pslb.location_from,

prt.measure_unit,

pslb.created_by, pslh.booking_sign

FROM picking_list pkl

JOIN pickslip_booked pslb ON pkl.picking_listno_i = pslb.picking_listno_i

JOIN part prt ON pslb.partno = prt.partno

JOIN pickslip_header pslh ON pslb.pickslipno = pslh.pickslipno

``sql
LEFT JOIN history hs ON pslb.pickslipseqno_i = hs.pickslipseqno_i AND (hs.vm in ('AS','AA','T','TT'))
`

``sql
LEFT JOIN wp_assignment wpa ON hs.event_perfno_i = wpa.event_perfno_i
`

``sql
LEFT JOIN wp_header wph ON wpa.wpno_i = wph.wpno_i
`

``sql
LEFT JOIN wo_header woh ON  hs.event_perfno_i = woh.event_perfno_i
`

WHERE pkl.picking_listno_i = 146874

# RESOURCES

Request liên kết với rm_resource_request thông qua cặp dữ liệu request_owner_amos_type và request_owner_amos_key theo bảng sau

| Request owner | request_owner_amos_type  (XXXX) | request_owner_amos_key = Primary key of request owner (YYYY) | Note |

| --- | --- | --- | --- |

| A/C Workpackage | WP | wp_header.wpno_i |  |

| Work Step | WS | wo_text_description.descno_i |  |

| CM Workstep | CM_WOSC | wo_header.event_perfno_i |  |

rm_calendar_entry: chứa các reserved resource (reservation) và vì thế gắn với các thời điểm cụ thể (thường để làm production planning). Request liên kết với rm_resource_request thông qua cặp dữ liệu request_owner_amos_type và request_owner_amos_key theo bảng sau

| Request owner | request_owner_amos_type  (XXXX) | request_owner_amos_key = Primary key of request owner (YYYY) | Note |

| --- | --- | --- | --- |

| Resource Request | RES_REQ | rm_resource_request. resource_request_noi |  |

| Work Step | WSL | workstep_link. workstep_linkno_i |  |

| Workorder | WO | wo_header.event_perfno_i |  |

| Aircraft Workpackage | WP | wp_header.wpno_i |  |

| Component Workpackage | WPCOM | wp_header.wpno_i |  |

Chi tiết của reserved resource (chẳng hạn MAINTENANCE POSITION) thì liên kết với rm_calendar_entry qua cặp dữ liệu resource_amos_type và resource_amos_key theo bảng sau:

| Reserved resource | resource _amos_type  (XXXX) | resource _amos_key = Primary key of resource  (YYYY) | Note |

| --- | --- | --- | --- |

| Address | AD | address .address_i |  |

| Rotable | RO | rotables.psn |  |

| User sign | SG | sign.employee_no_i | Employee (not Login sign) |

### SQL

Maintenance Position of workpackage

SELECT wph.wpno, addr.name,

rmc.start_date, rmc.start_time, rmc.end_date, rmc.end_time,

rmc.request_owner_amos_type, rmc.request_owner_amos_key,

rmc.wpno_i,

rmc.resource_amos_type, rmc.resource_amos_key,

rmc.resource_type_noi, rmc.resource_category,

rmc.resource_calendar_type,

rmc.state

FROM wp_header wph

``sql
LEFT JOIN rm_calendar_entry rmc ON request_owner_amos_type = 'WP' AND wph.wpno_i = request_owner_amos_key AND rmc.resource_category = 'FACILITY'
`

``sql
LEFT JOIN address addr ON  resource_amos_type = 'AD' AND resource_amos_key = addr.address_i
`

WHERE calendar_entry_noi >= 578263

# APPROVAL CONTROL

### Giải thích

Mối quan hệ giữa approval configuration và xml rule là 1: 1. Mỗi lần tạo rule thì sẽ cũng tạo mới một approval configuration. Rule của approval control được quản lý chung với các rule của hệ thống.

Mỗi rule có một hoặc nhiều step, mỗi step có thể có một hoặc nhiều Response. Điều đặc biết là Rule/ Approval Configuration không duy trì theo kiểu Rule/ Approval Configuration > Step > Response mà lại theo kiểu Rule/ Approval Configuration >  Response với Response chứa step index nhưng lable của step thì chứa trong approval_step trong trường hợp label của step đầu tiên bị sửa khác với mặc định hoặc các step thứ 2 trở đi.

Các document (Order, Bill, Invoice, Workorder, Modification, Publication, Maintenance program revision) kết nối với approval request header thông qua approval_document.document_type  và approval_document.document_key như sau

| Document | document_type    (XXXX) | document_key = Primary key of document (YYYY) | Note |

| --- | --- | --- | --- |

| Order header | ORDER | od_header. orderno_i |  |

| Order detail | ORDER_DE | od_detail. detailno_i |  |

| Bill | BI | bill_header. bill_header_i |  |

| Invoice | IVC | od_invoice. invoiceno_i |  |

| Workorder | WO | wo_header.event_perfno_i |  |

| Modification | EO | doc_header. docno_i |  |

| Publication | PM | pm_publication.pm_publicationno_i |  |

| MMP revision | MPREV | msc_mp_revision.revisionno_i |  |

| OMP revision | MPROP | msc_operator_revision. op_revisionno_i |  |

approval_document có thể được xem là approval request, approval_document_detail có thể xem là các response còn approval_doc_det_resp là reply

Khi một có một sự kiện làm kích hoạt approval control thì AMOS tạo một bản responsible giống y chang phần responsible của Rule/ approval configure áp dụng với đối tượng để tạo nên một Approval request detail (approval_document_detail). Chỉ có điều đặc biệt ở đây là responsible của configuration sẽ được rã ra (nếu dạng list) và đưa vào bảng approval_resp_to_type (vì vậy nếu muốn tạo tương ứng 1-1 thì phải nối các thành phần của một responsible của approval request lại với nhau).

| Responsible (approval configuration) | Responsible (approval request) | Note |

| --- | --- | --- |

| approval_responsibles.chain_position | approval_document_detail.chain_position |  |

| approval_responsibles.responsible_type | approval_document_detail.responsible_type |  |

| approval_responsibles.responsible | approval_resp_to_type.approval_responsible_name | Responsible ở configuration dạng list sẽ được phân rã ra từng thành phần trong approval_resp_to_type |

| approval_responsibles.resp.evaluation_mode | approval_document_detail.resp.evaluation_mode |  |

| approval_responsibles.resp.evaluation_value | approval_document_detail.resp.evaluation_value |  |

Có để 3 state được quản lý ở đây là state của approval request (approval_document), response (approval_document_detail)  và reply (approval_doc_det_resp). Trong đó state của response được tính toán dựa vào state của các reply theo evaluation setting (evaluation_mode, evaluation_value) , state của approval request được tính toán dựa vào state của step (state đệm)  trong đó state của step được tính theo state của response

Định danh của người reply, ngày/ giờ của reply được ghi nhận trong approval_doc_det_resp (reply), tuy nhiên trường hợp người dùng tác động trực tiếp vào response thì các thông tin này lại ghi vào approval_document_detail (response).

### SQL

Approval control configuration

``sql
SELECT rls.xml_rule_set_id doc_type, rls.position + 1 rule_position,
`

apc.ruleno_i, apc.approval_configurationno_i, rle.rule_id,  rle.description, rls.active,

resp.chain_position step_position, CASE WHEN aps.step_label IS NULL THEN 'Step ' || CAST(resp.chain_position AS VARCHAR) ELSE aps.step_label END step_label,

resp.approval_responsiblesno_i, resp.responsible_type, resp.responsible, resp.evaluation_mode, resp.evaluation_value, resp.status

FROM approval_configuration apc

JOIN xml_rule rle ON apc.ruleno_i = rle.xmlruleno_i

JOIN xml_rule_set_elt rls ON rle.xmlruleno_i = rls.xmlruleno_i

``sql
LEFT JOIN approval_responsibles resp ON apc.approval_configurationno_i= resp.approval_configurationno_i AND resp.status = 0
`

``sql
LEFT JOIN approval_step aps ON apc.ruleno_i = aps.ruleno_i AND resp.chain_position = aps.chain_position
`

ORDER BY  doc_type, rule_position, apc.ruleno_i, step_position

Approval control process

``sql
SELECT adoc.approval_documentno_i, adoc.document_type, adoc.document_key, adoc.trigger_point, adoc.approval_state request_state,
`

adoc.approval_type, adoc.sub_document_type, adoc.sub_document_key, adoc.rule_id, rle.rule_id,  rle.description, rls.active,

adod.chain_position step_no, adod.approval_doc_detailno_i, adod.responsible_type, arst.i_approval_responsible_name, adod.evaluation_mode, adod.evaluation_value,

adod.approval_state detail_state, adod.replied_by detail_replied_by,

date '1971-12-31' + adod.reply_date detail_reply_date,

trim(to_char(floor(adod.reply_time/60),'00')) || ':' || trim(to_char(mod(adod.reply_time,60),'00')) detail_reply_time,

arsp.approval_state reply_state,

arsp.replied_by, date '1971-12-31' + arsp.reply_date reply_date,

trim(to_char(floor(arsp.reply_time/60),'00')) || ':' || trim(to_char(mod(arsp.reply_time,60),'00')) reply_time,

arsp.remarks

FROM approval_document adoc

JOIN approval_configuration apc ON adoc.rule_id = apc.ruleno_i

JOIN xml_rule rle ON apc.ruleno_i = rle.xmlruleno_i

JOIN xml_rule_set_elt rls ON rle.xmlruleno_i = rls.xmlruleno_i

``sql
LEFT JOIN approval_document_detail adod ON adoc.approval_documentno_i = adod.approval_documentno_i
`

LEFT JOIN

``sql
(SELECT approval_doc_detailno_i, STRING_AGG(approval_responsible_name, '; ' ORDER BY approval_responsible_name) i_approval_responsible_name
`

FROM approval_resp_to_type

GROUP BY approval_doc_detailno_i) arst ON adod.approval_doc_detailno_i = arst.approval_doc_detailno_i

``sql
LEFT JOIN approval_doc_det_resp arsp ON adod.approval_doc_detailno_i = arsp.approval_doc_detailno_i
`

``sql
WHERE (adoc.document_key IN (9703, 11471) AND adoc.document_type = 'PM') OR (adoc.document_key = 7844521 AND adoc.document_type = 'WO')
`

ORDER BY adoc.document_type , adoc.approval_documentno_i , rle.rule_id, step_no

# HISTORY OF EVENTS/ TRANSACTIONS/ RECORDS

bohi_version, bohi_changes, bohi_info

Đối tượng AMOS (thể hiện qua mime_type) nối với bohi_version qua primkey và mime_type, trong đó primkey thường là ID của đối tượng AMOS

### SQL

Lịch sử thay đổi của Taskcard/ Workorder

``sql
SELECT hiv.mime_type mime_type, hiv.primkey primkey,
`

hiv.versionno_i versionno_i, hiv.description version, hiv.parent ver_parent,

NULL sub_versionno_i,  NULL sub_version, NULL sub_ver_parent,

hic.changesno_i changesno_i,  hic.action chg_action,

hii.infono_i infono_i, hii.action inf_action

FROM bohi_version hiv

``sql
LEFT JOIN bohi_changes hic ON hiv.versionno_i = hic.versionno_i
`

``sql
LEFT JOIN bohi_info hii ON hic.changesno_i = hii.changesno_i
`

``sql
WHERE hiv.mime_type IN ('WO', 'ME', 'MET') AND hiv.primkey = 6096816
`

UNION ALL

``sql
SELECT hiv.mime_type mime_type, hiv.primkey primkey,
`

hiv.versionno_i versionno_i, hiv.description version, hiv.parent ver_parent,

hiv2.versionno_i sub_versionno_i, hiv2.description sub_version, hiv2.parent sub_ver_parent,

hic.changesno_i changesno_i,  hic.action chg_action,

hii.infono_i infono_i, hii.action inf_action

FROM bohi_version hiv

``sql
LEFT JOIN bohi_version hiv2 ON hiv.versionno_i = hiv2.parent
`

``sql
LEFT JOIN bohi_changes hic ON hiv2.versionno_i = hic.versionno_i
`

``sql
LEFT JOIN bohi_info hii ON hic.changesno_i = hii.changesno_i
`

``sql
WHERE hiv.mime_type IN ('WO', 'ME', 'MET') AND hiv.primkey = 6096816
`

ORDER BY versionno_i, sub_versionno_i, changesno_i

# LOGIN SIGN vs USER SIGN

Login sign: APN 14 – Login Admin (Access Right, Licence,…). Bảng dữ liệu: menu_user. Không chứa thông tin của người sở hữu login. Thông tin của người sở hữu login gắn liền với User sign trùng với Login sign trong bảng sign. Bảng để transfer dữ liệu là XAMOSUSR.

User sign: APN 146 – Staff Management (Employee data). Bảng dữ liệu: sign. Bảng để transfer dữ liệu là XPQSEMP.

AMOSeTL login được cấp theo User sign. Role của AMOSeTL login được thể hiện trong etl_role của bảng sign.

totp_info: chứa dữ liệu liên quan đến Time-based OTP của các AMOSeTL login, với mỗi user, dữ liệu bảng chỉ có khi đã được cấp authentication

### SQL

Login-sign và login holder data

SELECT menu_user.login_sign,

sign.lastname, sign.firstname, sign.department,

menu_user.last_access_date,  menu_user.access_counter,  menu_user.expire_date,   menu_user.external_access,   menu_user.group_login,  menu_user.user_logging,

menu_user.status

FROM menu_user

``sql
LEFT JOIN sign ON menu_user.login_sign = sign.user_sign
`

WHERE menu_user.status = 0

AND ( menu_user.expire_date = 0  OR menu_user.expire_date > 19603)

AMOSeTL login (mode and authentication)

``sql
SELECT sign.user_sign,  sign.lastname, sign.firstname, sign. etl_role,
`

CASE

WHEN otp.user_sign IS NULL THEN 'N'

ELSE 'Y'

END authentication,

sign.email

FROM sign

``sql
LEFT JOIN totp_info  otp ON sign.user_sign = otp.user_sign
`

``sql
WHERE sign. etl_role IN ('PILOT', 'CABIN', 'MAINT')
`

# SIGNING EVENT

Signing event được cấu hình thông qua bảng auth_signing_event, trong đó el. Signature setting được thể hiện ở el_signature_config (defines the electronic signature setting:)

-1:	Not usable for electronic signature (not applicable).

0:	Electronic signature is disabled.

1:   	Internal electronic signature is used.

2:   	External electronic signature is used.

Mỗi signing event có thể không có hoặc có một hoặc nhiều Required skill.

Description, name của signing event và tree có thể là hardcode

Kích hoạt tất cả các e-sign event

UPDATE auth_signing_event

SET self_trusted = 'N',

force_el_signature = 'N',

el_signature_config = 1,

mutator = 'VAE00839',

mutation = CURRENT_DATE – date '1971-12-31',

mutation_time = 0

``sql
WHERE (el_signature_config = 0) or (el_signature_config = 2)
`