# القوانين والمعادلات المستخدمة في المشروع
# Formulas and Equations Used in the Project

## المحتويات / Contents
1. [معاملات الترانزستور / Transistor Parameters](#transistor-parameters)
2. [حساب المساحة / Area Calculations](#area-calculations)
3. [حساب السعة / Capacitance Calculations](#capacitance-calculations)
4. [حساب المقاومة / Resistance Calculations](#resistance-calculations)
5. [حساب التأخير / Delay Calculations](#delay-calculations)
6. [حساب الطاقة / Power Calculations](#power-calculations)
7. [معدل نقل البيانات / Bit Rate Calculations](#bit-rate-calculations)
8. [بوابات CMOS / CMOS Gates](#cmos-gates)

---

## 1. Transistor Parameters / معاملات الترانزستور

### نسبة العرض إلى الطول / Aspect Ratio (W/L)
```
W/L = Width / Length
```
- **W**: عرض الترانزستور (µm) / Transistor width
- **L**: طول القناة (µm) / Channel length

### سعة أكسيد البوابة / Gate Oxide Capacitance
```
Cox = Oxide capacitance per unit area (F/cm²)
```
القيمة النموذجية / Typical value:
- 45nm process: Cox = 1.5×10⁻¹⁴ F/cm²

---

## 2. Area Calculations / حساب المساحة

### مساحة ترانزستور واحد / Single Transistor Area
```
A_transistor = W × L
```
حيث / where:
- **W**: عرض الترانزستور (µm)
- **L**: طول القناة (µm)
- **A**: المساحة (µm²)

### المساحة الكلية للبوابة / Total Gate Area
```
A_total = Σ(A_PMOS) + Σ(A_NMOS)
```

**أمثلة / Examples:**

#### بوابة NOT / NOT Gate (Inverter)
```
A_NOT = A_PMOS + A_NMOS
      = (W_p × L) + (W_n × L)
```

#### بوابة NAND بـ n مدخلات / n-input NAND Gate
```
A_NAND = n × (W_p × L) + n × (W_n_series × L)
حيث / where: W_n_series = n × W_n
```

#### بوابة NOR بـ n مدخلات / n-input NOR Gate
```
A_NOR = n × (W_p_series × L) + n × (W_n × L)
حيث / where: W_p_series = n × W_p
```

---

## 3. Capacitance Calculations / حساب السعة

### سعة البوابة / Gate Capacitance
```
Cg = Cox × W × L
```
حيث / where:
- **Cox**: سعة الأكسيد لكل وحدة مساحة (F/cm²)
- **W**: العرض (µm)
- **L**: الطول (µm)
- تحويل الوحدات / Unit conversion: µm² → cm² (multiply by 10⁻⁸)

**الصيغة الكاملة / Complete formula:**
```
Cg = Cox × (W × L × 10⁻⁸)
```

### السعة الكلية / Total Capacitance
```
C_total = Cg_input + C_load + C_wire
```
حيث / where:
- **Cg_input**: سعة مدخلات البوابة (F)
- **C_load**: سعة الحمل (F)
- **C_wire**: سعة الأسلاك (F)

---

## 4. Resistance Calculations / حساب المقاومة

### مقاومة الترانزستور في حالة التوصيل / Transistor On-Resistance
```
R_on = L / (μ × Cox × W × (Vdd - Vth))
```
حيث / where:
- **L**: طول القناة (m)
- **μ**: تنقلية الناقلات (cm²/V·s)
- **Cox**: سعة الأكسيد (F/m²)
- **W**: عرض الترانزستور (m)
- **Vdd**: جهد التغذية (V)
- **Vth**: جهد العتبة (V)

**ملاحظات / Notes:**
- بالنسبة لـ PMOS: μ_p ≈ 0.4 × μ_n
- For PMOS: μ_p ≈ 0.4 × μ_n

### مقاومة الترانزستورات على التوالي / Series Resistance
```
R_series = R₁ + R₂ + ... + Rₙ
```

### مقاومة الترانزستورات على التوازي / Parallel Resistance
```
1/R_parallel = 1/R₁ + 1/R₂ + ... + 1/Rₙ
```

**للترانزستورات المتماثلة / For identical transistors:**
```
R_parallel = R / n
```

---

## 5. Delay Calculations / حساب التأخير

### تأخير الانتشار (نموذج RC) / Propagation Delay (RC Model)
```
td = 0.69 × R × C
```
حيث / where:
- **td**: تأخير الانتشار (s)
- **R**: مقاومة الترانزستور (Ω)
- **C**: السعة الكلية (F)
- **0.69**: ثابت للتأخير من 0% إلى 50% / Constant for 0% to 50% delay

**تأخير أكثر دقة / More accurate delay:**
```
td = 0.69 × R_eq × C_total
```
حيث / where:
```
R_eq = (R_pull_up + R_pull_down) / 2
```

### التأخير للبوابات المركبة / Delay for Composite Gates

#### تأخير AND (NAND + NOT)
```
td_AND = td_NAND + td_NOT
       = 0.69 × R_NAND × C_NAND + 0.69 × R_NOT × C_NOT
```

#### تأخير OR (NOR + NOT)
```
td_OR = td_NOR + td_NOT
      = 0.69 × R_NOR × C_NOR + 0.69 × R_NOT × C_NOT
```

### التأخير في المسار الحرج / Critical Path Delay
```
td_critical = td_NOT(input) + td_AND + td_OR
```

---

## 6. Power Calculations / حساب الطاقة

### الطاقة الديناميكية / Dynamic Power
```
P_dynamic = α × C_total × Vdd² × f
```
حيث / where:
- **α**: معامل النشاط (0 إلى 1) / Activity factor (0 to 1)
- **C_total**: السعة الكلية (F)
- **Vdd**: جهد التغذية (V)
- **f**: تردد التشغيل (Hz)

**القيم النموذجية لـ α / Typical α values:**
- α = 0.1 to 0.5 (معظم الدوائر / most circuits)
- α = 0.5 (الافتراضي / default)

### الطاقة الثابتة (التسرب) / Static Power (Leakage)
```
P_static = Vdd × I_leakage × N
```
حيث / where:
- **Vdd**: جهد التغذية (V)
- **I_leakage**: تيار التسرب لكل ترانزستور (A)
- **N**: عدد الترانزستورات / Number of transistors

**القيم النموذجية / Typical values:**
- 45nm: I_leakage ≈ 1-10 pA per transistor

### الطاقة الكلية / Total Power
```
P_total = P_dynamic + P_static
```

**الطاقة الكلية للدائرة / Total Circuit Power:**
```
P_circuit = Σ(P_gate1 + P_gate2 + ... + P_gateN)
```

---

## 7. Bit Rate Calculations / حساب معدل نقل البيانات

### الحد الأقصى لمعدل نقل البيانات / Maximum Bit Rate
```
BR_max = 1 / (2 × td_critical)
```
حيث / where:
- **BR_max**: أقصى معدل نقل بيانات (bits/s)
- **td_critical**: تأخير المسار الحرج (s)
- **2**: معامل للأخذ في الاعتبار أوقات الإعداد والتثبيت / Factor for setup/hold times

**بالوحدات العملية / In practical units:**
```
BR_max (Gbps) = 1 / (2 × td_critical (s)) × 10⁻⁹
```

### التردد الأقصى / Maximum Frequency
```
f_max = 1 / td_critical
```

---

## 8. CMOS Gates / بوابات CMOS

### بوابة NOT (العاكس) / NOT Gate (Inverter)
```
Structure: 1 PMOS + 1 NMOS
```

**المعادلات / Equations:**
```
Area = W_p × L + W_n × L
C_total = Cox × W_p × L + Cox × W_n × L + C_load
R_eq = (R_p + R_n) / 2
td = 0.69 × R_eq × C_total
P = α × C_total × Vdd² × f + Vdd × I_leak × 2
```

### بوابة NAND بـ n مدخلات / n-input NAND Gate
```
Structure: n PMOS (parallel) + n NMOS (series)
```

**تعديل الحجم / Sizing:**
```
W_PMOS = W_p (unchanged)
W_NMOS_series = n × W_n (to maintain same resistance)
```

**المعادلات / Equations:**
```
Area = n × (W_p × L) + n × (n × W_n × L)
C_total = n × [Cox × W_p × L + Cox × (n × W_n) × L] + C_load
R_NMOS_series = n × R_n (series)
R_PMOS_parallel = R_p / n (parallel)
R_eq = (R_NMOS_series + R_PMOS_parallel) / 2
td = 0.69 × R_eq × C_total
P = α × C_total × Vdd² × f + Vdd × I_leak × (2n)
```

### بوابة NOR بـ n مدخلات / n-input NOR Gate
```
Structure: n PMOS (series) + n NMOS (parallel)
```

**تعديل الحجم / Sizing:**
```
W_PMOS_series = n × W_p (to maintain same resistance)
W_NMOS = W_n (unchanged)
```

**المعادلات / Equations:**
```
Area = n × (n × W_p × L) + n × (W_n × L)
C_total = n × [Cox × (n × W_p) × L + Cox × W_n × L] + C_load
R_PMOS_series = n × R_p (series)
R_NMOS_parallel = R_n / n (parallel)
R_eq = (R_PMOS_series + R_NMOS_parallel) / 2
td = 0.69 × R_eq × C_total
P = α × C_total × Vdd² × f + Vdd × I_leak × (2n)
```

### بوابة AND (تنفيذ بـ NAND + NOT) / AND Gate (NAND + NOT implementation)
```
Structure: NAND + NOT
```

**المعادلات / Equations:**
```
Area_AND = Area_NAND + Area_NOT
C_total = C_NAND + C_NOT
td_AND = td_NAND + td_NOT
P_AND = P_NAND + P_NOT
```

### بوابة OR (تنفيذ بـ NOR + NOT) / OR Gate (NOR + NOT implementation)
```
Structure: NOR + NOT
```

**المعادلات / Equations:**
```
Area_OR = Area_NOR + Area_NOT
C_total = C_NOR + C_NOT
td_OR = td_NOR + td_NOT
P_OR = P_NOR + P_NOT
```

---

## 9. Optimization Formulas / قوانين التحسين

### تحسين المساحة / Area Optimization
```
minimize: A_total = Σ A_gates
```

**الهدف / Objective:**
- تقليل عدد البوابات / Minimize gate count
- استخدام تبسيط كارنوف / Use K-map simplification
- تقليل عدد الترانزستورات / Reduce transistor count

### تحسين الطاقة / Power Optimization
```
minimize: P_total = α × C × Vdd² × f + Vdd × I_leak × N
```

**الاستراتيجيات / Strategies:**
- تقليل التردد / Reduce frequency
- تقليل السعة / Reduce capacitance
- تقليل عدد الترانزستورات / Reduce transistor count

**إيجاد التردد الأمثل / Finding optimal frequency:**
```
Test f ∈ {1MHz, 10MHz, 100MHz, 500MHz, 1GHz}
Select f where P_total is minimum
```

### تحسين السرعة / Speed Optimization
```
maximize: BR_max = 1 / (2 × td_critical)
equivalently: minimize td_critical
```

**الاستراتيجيات / Strategies:**
- تقليل التأخير / Minimize delay
- زيادة عرض الترانزستورات / Increase transistor widths
- تشغيل عند ترددات عالية / Operate at high frequencies

---

## 10. K-map Simplification / تبسيط خريطة كارنوف

### تمثيل المصطلحات الصغرى / Minterm Representation
```
Minterm m_i corresponds to binary representation of i
```

**لـ 3 متغيرات (A, B, C) / For 3 variables (A, B, C):**
```
m₀ = A'·B'·C' (000)
m₁ = A'·B'·C  (001)
m₂ = A'·B·C'  (010)
m₃ = A'·B·C   (011)
m₄ = A·B'·C'  (100)
m₅ = A·B'·C   (101)
m₆ = A·B·C'   (110)
m₇ = A·B·C    (111)
```

### تجميع المصطلحات / Grouping Terms
```
Group sizes: 1, 2, 4, or 8 minterms
Must be powers of 2
Must be adjacent (differ by 1 bit)
```

**قواعد التجميع / Grouping rules:**
- مجموعة من 1: جميع المتغيرات موجودة / Group of 1: all variables present
- مجموعة من 2: متغير واحد محذوف / Group of 2: one variable eliminated
- مجموعة من 4: متغيران محذوفان / Group of 4: two variables eliminated
- مجموعة من 8: جميع المتغيرات محذوفة (= 1) / Group of 8: all variables eliminated (= 1)

---

## 11. Parameter Typical Values / القيم النموذجية للمعاملات

### عملية 45nm / 45nm Process
```
Process Technology: 45 nm
Supply Voltage (Vdd): 1.0 V
Threshold Voltage (Vth): 0.4 V
Mobility (μ_n): 400 cm²/(V·s)
Mobility (μ_p): 160 cm²/(V·s) [≈ 0.4 × μ_n]
Oxide Capacitance (Cox): 1.5×10⁻¹⁴ F/cm²
Temperature: 300 K (27°C)

NMOS Width: 0.18 µm (4× minimum)
PMOS Width: 0.36 µm (2× NMOS)
Channel Length: 0.045 µm (minimum)

Load Capacitance: 1 fF (10⁻¹⁵ F)
Wire Capacitance: 0.1 fF/µm (10⁻¹⁶ F/µm)
Leakage Current: 1 pA per transistor (10⁻¹² A)
Activity Factor: 0.5
```

### عملية 90nm / 90nm Process
```
Process Technology: 90 nm
Supply Voltage (Vdd): 1.2 V
Threshold Voltage (Vth): 0.45 V
Mobility (μ_n): 350 cm²/(V·s)
Oxide Capacitance (Cox): 1.2×10⁻¹⁴ F/cm²

NMOS Width: 0.36 µm
PMOS Width: 0.72 µm
Channel Length: 0.09 µm

Load Capacitance: 2 fF
Leakage Current: 0.5 pA per transistor
```

---

## 12. Unit Conversions / تحويل الوحدات

### المساحة / Area
```
1 µm² = 10⁻⁸ cm² = 10⁻¹² m²
```

### السعة / Capacitance
```
1 F = 10⁹ nF = 10¹² pF = 10¹⁵ fF
1 fF = 10⁻¹⁵ F (femtofarad)
```

### التيار / Current
```
1 A = 10³ mA = 10⁶ µA = 10⁹ nA = 10¹² pA
1 pA = 10⁻¹² A (picoampere)
```

### الطاقة / Power
```
1 W = 10³ mW = 10⁶ µW = 10⁹ nW
```

### الزمن / Time
```
1 s = 10³ ms = 10⁶ µs = 10⁹ ns = 10¹² ps
```

### التردد / Frequency
```
1 Hz = 10⁻³ kHz = 10⁻⁶ MHz = 10⁻⁹ GHz
1 GHz = 10⁹ Hz
```

---

## 13. Example Calculations / أمثلة على الحسابات

### مثال 1: حساب مساحة بوابة NOT / Example 1: NOT Gate Area
```
Given:
W_PMOS = 0.36 µm
W_NMOS = 0.18 µm
L = 0.045 µm

Calculation:
A_PMOS = 0.36 × 0.045 = 0.0162 µm²
A_NMOS = 0.18 × 0.045 = 0.0081 µm²
A_total = 0.0162 + 0.0081 = 0.0243 µm²
```

### مثال 2: حساب تأخير بوابة NAND / Example 2: NAND Gate Delay
```
Given:
n = 2 inputs
W_NMOS_series = 2 × 0.18 = 0.36 µm
R_n = 100 kΩ (example)
C_total = 2 fF

Calculation:
R_series = 2 × 100k = 200 kΩ
td = 0.69 × 200k × 2×10⁻¹⁵
   = 0.69 × 2 × 10⁻¹⁰
   = 1.38 × 10⁻¹⁰ s
   = 138 ps
```

### مثال 3: حساب الطاقة الديناميكية / Example 3: Dynamic Power
```
Given:
C_total = 10 fF = 10×10⁻¹⁵ F
Vdd = 1.0 V
f = 1 GHz = 10⁹ Hz
α = 0.5

Calculation:
P_dynamic = 0.5 × 10×10⁻¹⁵ × (1.0)² × 10⁹
          = 0.5 × 10×10⁻⁶
          = 5 µW
```

### مثال 4: حساب معدل النقل / Example 4: Bit Rate
```
Given:
td_critical = 150 ps = 150×10⁻¹² s

Calculation:
BR_max = 1 / (2 × 150×10⁻¹²)
       = 1 / (300×10⁻¹²)
       = 3.33×10⁹ bits/s
       = 3.33 Gbps
```

---

## المراجع / References

1. **Digital Integrated Circuits** - Jan M. Rabaey
2. **CMOS VLSI Design** - Neil Weste & David Harris
3. **Modern VLSI Design** - Wayne Wolf
4. **Semiconductor Device Fundamentals** - Robert Pierret

---

## ملاحظات إضافية / Additional Notes

### دقة الحسابات / Calculation Accuracy
- هذه المعادلات هي نماذج من الدرجة الأولى / These are first-order models
- للحسابات الدقيقة، استخدم محاكيات SPICE / For accurate calculations, use SPICE simulators
- التأثيرات من الدرجة الثانية مهملة / Second-order effects are neglected

### الافتراضات / Assumptions
- درجة حرارة ثابتة / Constant temperature
- لا توجد تأثيرات طفيلية كبيرة / No significant parasitic effects
- مفاتيح مثالية / Ideal switching
- لا توجد تأثيرات قناة قصيرة / No short-channel effects

---

**تم الإنشاء / Created**: December 2, 2025
**الإصدار / Version**: 1.0
**اللغة / Language**: Python 3
**المشروع / Project**: Digital Circuit Optimizer
