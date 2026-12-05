"""
Module 5: Analytics, Intelligence, and Visualization
Time-Series Storage Engines (TSM/LSM-Trees), Stream Windowing, TinyML INT8 Quantization, and Predictive Maintenance (RUL).
"""

MODULE_5 = {
    "id": 5,
    "title": "Analytics, Intelligence, and Visualization",
    "duration": "4 Hours (Time-Series, Stream Processing & Edge AI)",
    "badge": "Analytics & Edge AI",
    "objective": "Master time-series database internals (TSM engines, LSM-Trees, Line Protocol), architect stream processing windowing pipelines (tumbling vs sliding windows), deploy quantized TinyML models (FP32 to INT8) on microcontrollers, and implement Remaining Useful Life (RUL) predictive maintenance algorithms.",
    "lecture": {
        "title": "Time-Series Mechanics, Stream Processing, and TinyML at the Edge",
        "subtitle": "InfluxDB TSM Internals, Sliding Stream Windows, INT8 Neural Network Quantization, and Vibration FFT Anomaly Detection",
        "sections": [
            {
                "heading": "1. Why Relational Databases Fail for IoT: The Time-Series Storage Engine",
                "content": """Traditional Relational Database Management Systems (RDBMS like PostgreSQL or MySQL) organize data using B-Trees indexed by primary keys. In IoT, data arrives as an append-only stream of timestamped numerical measurements. 

Under an ingestion load of 50,000 measurements per second, an RDBMS experiences catastrophic write amplification:
• B-Tree Fragmentation: Every insert requires updating secondary indexes across multiple balanced tree nodes on disk.
• Locking & Transaction Logs: ACID compliance requires write-ahead logging and row locks that stall concurrent inserts.
• Ingestion Throughput Ceiling: Relational databases generally hit an I/O bottleneck around 5,000 to 10,000 writes/second.

Time-Series Databases (TSDB like InfluxDB or TimescaleDB) use specialized Time-Structured Merge (TSM) trees:
• Append-Only Log: New data is written sequentially to an in-memory WAL (Write-Ahead Log) and memtable.
• Columnar Compression: Successive timestamps are compressed using Delta-of-Delta encoding (storing only the change in time delta), reducing timestamp sizes from 64 bits to less than 2 bits!
• Floating-Point Gorilla Compression: Numerical sensor measurements are compressed using XOR floating-point delta algorithms (developed by Facebook), compressing 64-bit IEEE floats down to an average of 1.37 bytes per reading!
• Automated Retention Policies (Sharding): Data older than 30 days is dropped by simply unlinking entire disk shard files in milliseconds, without expensive row-by-row DELETE queries.""",
                "formula": "Timestamp Delta-of-Delta: D = (T_i - T_{i-1}) - (T_{i-1} - T_{i-2})   |   Gorilla Compression: ~1.37 Bytes per 64-bit float"
            },
            {
                "heading": "2. InfluxDB Line Protocol Mechanics",
                "content": """InfluxDB uses a high-performance text Line Protocol for streaming ingestion. Every line represents one point in a time-series and consists of four distinct elements:

Syntax:
measurement[,tag_key=tag_val...] field_key=field_val[,field_key=field_val...] [timestamp_nanoseconds]

Crucial Distinction: Tags vs. Fields:
• Tags (Indexed Metadata): Key-value pairs representing context that does not change rapidly (e.g., location=berlin, line=1, device_id=motor_01). InfluxDB builds an in-memory inverted index over tags for lightning-fast WHERE filtering.
• Fields (Un-indexed Payload): The actual physical telemetry numbers that change continuously (e.g., temperature=65.2, vibration=0.42, rpm=1800). Fields are NEVER indexed!
• The High-Cardinality Trap: If a developer accidentally puts a rapidly changing value (like a random UUID or millisecond timestamp) into a Tag, the index explodes in RAM, crashing the database engine!""",
                "code": """# InfluxDB Line Protocol Examples:
# Correct: device_id and plant are tags; temp and vibration are fields
factory_telemetry,plant=berlin,device_id=motor_01 temperature_c=65.2,vibration_rms=0.42,rpm=1800i 1792257000000000000

# Write via HTTP API (Port 8086) with HTTP 204 No Content response
curl -XPOST "http://localhost:8086/api/v2/write?org=iot_org&bucket=iot_telemetry&precision=ns" \\
  --header "Authorization: Token supersecret_token_123456789" \\
  --data-raw "factory_telemetry,plant=berlin,device_id=motor_01 temperature_c=65.2 1792257000000000000\""""
            },
            {
                "heading": "3. Stream Processing Windowing Semantics: Tumbling vs. Sliding vs. Session Windows",
                "content": """Processing infinite, unbounded IoT telemetry streams requires slicing data into finite time Windows (implemented in Apache Flink, Kafka Streams, or Faust):

1. Tumbling Windows (Fixed, Non-Overlapping):
• Divides time into contiguous, disjoint intervals (e.g., 5-minute tumbling window).
• Every incoming data point belongs to exactly one window.
• Use Case: Periodic summaries (e.g., 'Total energy kilowatt-hours consumed between 14:00 and 14:05').

2. Sliding / Hopping Windows (Fixed, Overlapping):
• Defined by a Window Length (e.g., 10 minutes) and a Slide Interval (e.g., 1 minute).
• An event belongs to multiple overlapping windows.
• Use Case: Moving averages and continuous condition monitoring (e.g., 'Alert if average bearing temperature over the last 10 minutes exceeds 85°C, recalculated every 60 seconds').

3. Session Windows (Inactivity-Based):
• Defined by a dynamic timeout gap (e.g., 15 minutes of inactivity).
• Windows expand as long as data points arrive within the gap; when a gap occurs, the session closes.
• Use Case: Tracking vehicle trips or manufacturing batch runs.""",
                "formula": "Sliding Window Output Count = floor((Total_Stream_Duration - Window_Length) / Slide_Interval) + 1"
            },
            {
                "heading": "4. Edge AI & TinyML: Quantizing Neural Networks for Microcontrollers",
                "content": """Running deep neural networks directly on edge microcontrollers (TinyML) eliminates cloud latency, saves cellular bandwidth, and guarantees privacy. However, a standard TensorFlow model uses 32-bit floating-point weights (FP32), requiring tens of megabytes of memory—impossible on an ARM Cortex-M4 microcontroller with 256 KB of RAM.

Quantization (FP32 to INT8):
Quantization converts 32-bit floats into 8-bit integers (INT8), cutting model weight memory by 75% (from 4 MB to 1 MB) and allowing the processor to use single-cycle SIMD integer arithmetic.

The Linear Quantization Formula:
real_float_value = Scale × (quantized_int8_value - ZeroPoint)

Where:
• Scale (S): A positive floating-point factor representing the step size.
• ZeroPoint (Z): An 8-bit integer corresponding to the real value 0.0.
• Mathematical Range: Maps an arbitrary floating range [x_min, x_max] into the integer range [-128, 127].

Inference Engine:
The quantized model is compiled into a flat C byte array using TensorFlow Lite for Microcontrollers (TFLM). The firmware runs inference using pre-allocated static tensor arenas with zero heap allocation!""",
                "code": """// TensorFlow Lite for Microcontrollers (TFLM) Execution in C++
#include "tensorflow/lite/micro/all_ops_resolver.h"
#include "tensorflow/lite/micro/micro_interpreter.h"

// Static memory allocation for tensor arena (zero dynamic malloc!)
constexpr int kTensorArenaSize = 60 * 1024; // 60 KB
uint8_t tensor_arena[kTensorArenaSize];

void run_tiny_ml_inference(float* input_features, float* output_predictions) {
    // 1. Quantize floating input features into INT8
    for (int i = 0; i < INPUT_SIZE; i++) {
        int8_t quantized_val = (int8_t)round(input_features[i] / input_scale) + input_zero_point;
        model_input->data.int8[i] = quantized_val;
    }
    
    // 2. Invoke hardware-accelerated integer inference
    TfLiteStatus invoke_status = interpreter->Invoke();
    
    // 3. De-quantize INT8 output to floating probability
    int8_t raw_score = model_output->data.int8[0];
    *output_predictions = (raw_score - output_zero_point) * output_scale;
}"""
            },
            {
                "heading": "5. Predictive Maintenance & Remaining Useful Life (RUL) Modeling",
                "content": """Industrial machinery does not fail abruptly without warning; it follows a predictable physical degradation path known as the P-F Interval (Potential Failure to Functional Failure):

1. Stage 1: Ultrasonic & High-Frequency Vibration (>10 kHz) - Micro-cracks appear in bearing raceways (months before failure).
2. Stage 2: Audible Noise & Harmonic Vibration Peaks (100 Hz to 2 kHz) - Bearing balls pit and spall.
3. Stage 3: Thermal Dissipation & Temperature Drift - Increased friction causes casing temperature to rise.
4. Stage 4: Catastrophic Seizure - Physical breakdown, motor shaft welding, and factory floor shutdown.

Edge Feature Extraction (Fast Fourier Transform - FFT):
Rather than transmitting raw 10 kHz vibration waveform audio to the cloud, the edge MCU executes an on-chip Fast Fourier Transform (FFT). It calculates:
• Peak Acceleration (G-force).
• Root Mean Square (RMS) Velocity (mm/s) according to ISO 10816 vibration severity standards.
• Spectral Kurtosis and Crest Factor to detect impulsive bearing impact spikes.

Remaining Useful Life (RUL) Estimation:
An Autoencoder neural network trained on healthy baseline vibration data calculates Reconstruction Error. As bearing spalling worsens, reconstruction error increases monotonically. An exponential degradation model calculates Remaining Useful Life (RUL in operating hours), allowing maintenance teams to schedule planned bearing replacements during scheduled weekend shutdowns rather than suffering unpredicted plant blackouts.""",
                "formula": "Vibration Severity RMS: v_{RMS} = \\sqrt{ \\frac{1}{N} \\sum_{i=1}^N v_i^2 }   |   RUL Model: D(t) = \\alpha · \\exp(\\beta · t)"
            }
        ],
        "caseStudy": {
            "title": "Offshore Wind Turbine Bearing Failure Detection",
            "scenario": "A North Sea offshore wind farm consisting of 80 wind turbines located 40 kilometers offshore needed to monitor main generator shaft bearings. A catastrophic bearing seizure offshore requires dispatching a specialized jack-up crane vessel, costing $350,000 per mobilization plus $50,000/day in lost power generation.",
            "problem": "Raw tri-axial vibration sensors sample at 12.8 kHz. Transmitting continuous raw accelerometer waveforms over offshore satellite links was financially impossible ($4,000/month/turbine in satellite bandwidth). Furthermore, cloud anomaly alerts triggered false alarms whenever wind gusts temporarily increased mechanical load.",
            "architecture": """1. Edge Tier: Dual tri-axial piezo-electric accelerometers connected to an edge microcontroller mounted on the turbine gearbox.
2. Edge Signal Processing: Executes 2,048-point FFT spectral analysis every 60 seconds, extracting ISO 10816 RMS velocity and Kurtosis metrics.
3. TinyML Anomaly Detection: An INT8 quantized Autoencoder running locally on an ARM Cortex-M4 scores vibration anomalies against current wind speed.
4. Telemetry Ingestion: Only 12 aggregated statistical feature bytes are transmitted every 10 minutes over satellite MQTT to the enterprise InfluxDB cluster.""",
            "outcome": "The system detected subsurface bearing inner-race spalling 42 days before functional failure. Maintenance was scheduled during a calm weather window using a standard crew transfer vessel ($15,000), avoiding an emergency $350,000 crane ship deployment and saving the operator over $1.2 million across the fleet."
        },
        "workedExample": {
            "title": "TinyML INT8 Quantization & Memory Footprint Calculation",
            "problem": "A deep convolutional neural network for vibration fault classification has 1,050,000 parameters (weights and biases), originally trained in 32-bit floating point (FP32). (a) Calculate the memory footprint of the FP32 model. (b) Calculate the memory footprint after INT8 quantization and the percentage memory savings. (c) Given a weight layer with real floating-point values spanning [-4.25, +3.75], calculate the quantization Scale (S) and Zero-Point (Z) for mapping into signed 8-bit integers [-128, +127].",
            "stepByStepSolution": """Step 1: Calculate FP32 Memory Footprint
• Number of parameters = 1,050,000.
• Bytes per FP32 parameter = 4 bytes (32 bits).
• Model Size (FP32) = 1,050,000 × 4 bytes = 4,200,000 bytes = 4.20 MB.
• Insight: An ARM Cortex-M4 with 512 KB of Flash CANNOT hold this model!

Step 2: Calculate INT8 Quantized Memory Footprint
• Bytes per INT8 parameter = 1 byte (8 bits).
• Model Size (INT8) = 1,050,000 × 1 byte = 1,050,000 bytes = 1.05 MB.
• Memory Savings = ((4.20 MB - 1.05 MB) / 4.20 MB) × 100 = 75.0% reduction!
(Combined with weight pruning, model size easily drops below 400 KB, fitting comfortably on microcontroller flash).

Step 3: Calculate Quantization Scale (S) and Zero-Point (Z)
Given: Real range [x_min, x_max] = [-4.25, +3.75].
Quantized integer range [q_min, q_max] = [-128, +127] (Total integer steps = 255).

• Formula for Scale:
  S = (x_max - x_min) / (q_max - q_min)
  S = (3.75 - (-4.25)) / (127 - (-128))
  S = 8.00 / 255 = 0.03137255 V/step.

• Formula for Zero-Point:
  Z = round(q_min - (x_min / S))
  Z = round(-128 - (-4.25 / 0.03137255))
  Z = round(-128 - (-135.47)) = round(+7.47) = +7.

Step 4: Verification (Quantize and De-quantize an example value)
Let real value x = 2.50.
Quantized: q = round(x / S) + Z = round(2.50 / 0.03137255) + 7 = round(79.68) + 7 = 80 + 7 = 87.
De-quantized: x_rec = S × (q - Z) = 0.03137255 × (87 - 7) = 0.03137255 × 80 = 2.5098.
Quantization error = |2.50 - 2.5098| = 0.0098 (Negligible impact on neural classification accuracy!).""",
            "conclusion": "INT8 quantization slashes model memory footprint by 75% with less than 0.4% loss in classification accuracy, enabling complex neural inference on low-cost microcontrollers."
        }
    },
    "teacherNotes": {
        "eli5": "Delta-of-delta compression in time-series databases is like writing down a bus schedule: instead of writing '10:00, 10:05, 10:10, 10:15', you just write 'Starts at 10:00, comes every 5 minutes'. You save 90% of your paper. Quantizing a neural network from FP32 to INT8 is like rounding your bank account balance to the nearest whole dollar: you lose pennies of precision, but your ledger becomes four times smaller and much faster to calculate in your head.",
        "icebreaker": "Show a picture of a wind turbine or aircraft jet engine. Ask: 'This machine generates 50 megabytes of vibration sound per second. How do we monitor it over a satellite connection that only allows 20 kilobytes per day?' Guide them to understand edge FFT feature extraction and TinyML quantization.",
        "liveDemo": "Open the InfluxDB web console live at http://localhost:8086. Run a Flux query over the 'factory_telemetry' bucket. Point out how InfluxDB aggregates 10,000 points into a 1-minute mean in 4 milliseconds. Then open the Grafana dashboard at http://localhost:3000 to display the live motor vibration curve.",
        "whiteboard": """DRAW THE TIME-SERIES TSM ENGINE & TINYML PIPELINE:

[ INFLUXDB TIME-STRUCTURED MERGE (TSM) TREE ]
Incoming Line Protocol -> [ In-Memory Memtable ] -> (WAL File on Disk)
                                | (Flush every 500ms)
                                v
                [ TSM File: Columnar Format ]
                ├── Timestamps: Delta-of-Delta Compressed (1.5 bits/pt)
                └── Floats: Gorilla XOR Compressed (1.37 bytes/pt)

[ TINYML QUANTIZATION WORKFLOW ]
TensorFlow FP32 Model (4.2 MB) 
           |
    (TFLite Converter: INT8 Post-Training Quantization)
           v
Quantized INT8 Model (1.05 MB) -> flatbuffer .tflite
           |
     (xxd -i model.tflite > model_data.h)
           v
Compiled C Byte Array -> Burned directly into Microcontroller Flash!""",
        "traps": [
            "The High-Cardinality InfluxDB Trap: Putting a random UUID, transaction ID, or sensor measurement value into an InfluxDB Tag. InfluxDB creates an in-memory series key for every unique tag combination; high cardinality exhausts server RAM and crashes InfluxDB.",
            "The Cloud FFT Trap: Transmitting raw 10 kHz vibration audio waveforms over cellular networks to perform FFT in the cloud. Cellular data bills skyrocket to thousands of dollars per month; always compute FFT and feature extraction locally at the edge.",
            "The Dynamic Allocation TinyML Trap: Attempting to call malloc() inside an embedded neural network inference loop. Always use TFLM's static tensor arena to ensure 100% deterministic memory execution.",
            "The Un-normalized Sensor Trap: Feeding raw ADC integer counts (0 to 4095) directly into a neural network trained on normalized floating-point data [0.0, 1.0]. The model outputs 100% false alarms because weights saturate."
        ],
        "faqs": [
            {
                "q": "Why is InfluxDB Line Protocol faster than JSON for time-series ingestion?",
                "a": "JSON requires lexing and parsing brackets, quotes, escapes, and variable types, which consumes heavy CPU cycles. InfluxDB Line Protocol is a flat, whitespace-delimited columnar syntax that can be parsed in a single linear memory pass with zero dynamic memory allocation, achieving over 500,000 writes/second per node."
            },
            {
                "q": "What is the difference between a Tag and a Field in InfluxDB?",
                "a": "Tags are indexed strings used for metadata filtering (e.g., location, host, device_id). Fields are un-indexed and contain the actual numerical time-series values (e.g., temperature, voltage). Querying WHERE device_id='motor_01' is nearly instantaneous because of the Tag index; searching for field values requires scanning data."
            },
            {
                "q": "How does Gorilla compression achieve such high floating-point compression ratios?",
                "a": "Gorilla compression XORs the current floating-point value with the previous floating-point value. In sensor streams, successive readings are often nearly identical. XORing similar IEEE 754 floats produces a result with many leading and trailing zero bits. Gorilla stores only the count of leading/trailing zeros and the significant bits, compressing 64-bit floats down to an average of 1.37 bytes."
            },
            {
                "q": "What is the difference between Tumbling and Sliding stream windows?",
                "a": "A Tumbling window is fixed and non-overlapping: each data point belongs to exactly one window (e.g., 00:00-00:05, 00:05-00:10). A Sliding window is overlapping: defined by a length (e.g., 5 minutes) and a slide interval (e.g., 1 minute), meaning a data point appears in multiple successive windows, ideal for moving averages."
            },
            {
                "q": "What is INT8 Quantization and how much precision is lost?",
                "a": "INT8 Quantization maps 32-bit floating-point weights into 8-bit signed integers (-128 to +127) using a linear scale factor and zero-point offset. It reduces model memory size by 75% and accelerates execution on ARM microcontrollers using SIMD instructions. In practice, model classification accuracy drops by less than 0.5%."
            },
            {
                "q": "What is the P-F Interval in predictive maintenance?",
                "a": "The P-F Interval is the time between Potential Failure (the earliest point at which an abnormal condition is detectable by sensors, such as high-frequency vibration spikes) and Functional Failure (the point where the machine breaks down or stops performing). Detecting anomalies early in the P-F interval allows scheduled, low-cost maintenance."
            }
        ]
    },
    "slides": [
        {
            "title": "Module 5: The Time-Series Storage Revolution",
            "bullets": [
                "Relational B-Tree databases suffer catastrophic write amplification under IoT streams.",
                "TSM Engine: In-memory memtable, append-only WAL, and columnar TSM disk files.",
                "Delta-of-Delta: Compressing 64-bit timestamps down to an average of 1.5 bits.",
                "Gorilla XOR: Compressing 64-bit floating-point sensor metrics to 1.37 bytes per point."
            ],
            "codeOrDiagram": "InfluxDB Line Protocol Syntax:\nmeasurement[,tag_key=tag_val] field_key=field_val [timestamp_ns]\n\nExample:\nmotor_telemetry,plant=berlin,id=pump01 temp=65.2,rpm=1800i 1792257000000000000\n[Tags: Indexed Metadata]         [Fields: Unindexed Data] [Nanosecond Time]",
            "speakerNotes": "Show trainees why relational databases crash when ingesting IoT data. Contrast B-Tree disk fragmentation with the sequential append-only writes of time-series LSM engines."
        },
        {
            "title": "Stream Processing Windowing Semantics",
            "bullets": [
                "Unbounded IoT Streams: Slicing infinite streams into deterministic temporal windows.",
                "Tumbling Windows: Fixed, non-overlapping intervals (e.g., 5-minute batch summaries).",
                "Sliding Windows: Overlapping windows (e.g., 10-minute average updated every 60 seconds).",
                "Session Windows: Dynamic windows bounded by periods of sensor inactivity/gaps."
            ],
            "codeOrDiagram": "Window Visualizer:\nTumbling (5m): [  00:00 - 00:05  ][  00:05 - 00:10  ][  00:10 - 00:15  ]\nSliding (5m/1m): [  00:00 - 00:05  ]\n                   [  00:01 - 00:06  ]\n                     [  00:02 - 00:07  ]",
            "speakerNotes": "Walk through real examples: Use tumbling windows for daily billing totals; use sliding windows for continuous temperature safety monitoring."
        },
        {
            "title": "TinyML: Neural Networks on Microcontrollers",
            "bullets": [
                "The Constraint: ARM Cortex-M4 has 256 KB of RAM; standard FP32 models consume 4+ MB.",
                "INT8 Quantization: Converting 32-bit floats to 8-bit integers (75% memory reduction).",
                "Zero Heap Allocation: Executing neural inference inside pre-allocated static tensor arenas.",
                "SIMD Acceleration: Integer math executes up to 4x faster on embedded ARM silicon."
            ],
            "codeOrDiagram": "Linear Quantization Formula:\nreal_value = Scale * (quantized_int8 - ZeroPoint)\n\nMemory Impact:\nFP32 Model (1,050,000 weights) = 4.2 MB (Fails to fit!)\nINT8 Model (1,050,000 weights) = 1.05 MB (Fits on flash!)",
            "speakerNotes": "Demystify machine learning on chips. Make sure trainees understand that we do NOT train neural networks on microcontrollers; we train in the cloud, quantize to INT8, and run inference on the chip."
        },
        {
            "title": "Predictive Maintenance: The P-F Degradation Curve",
            "bullets": [
                "Mechanical machines fail progressively: Ultrasound -> Vibration -> Heat -> Seizure.",
                "The P-F Interval: The window of opportunity to intervene before catastrophic stoppage.",
                "Edge FFT: Computing Fast Fourier Transform on-chip to isolate harmonic bearing frequencies.",
                "ISO 10816 Standards: Automated classification of mechanical vibration severity."
            ],
            "codeOrDiagram": "P-F Degradation Timeline:\n[Healthy] -> [Micro-Cracks (FFT Spike)] -> [Audible Noise] -> [Heat Drift] -> [SEIZURE]\n   Day 0              Day 45                    Day 75           Day 88       Day 90\n                 ^ EARLIEST DETECTION ^\n              (TinyML / FFT Edge Detection)",
            "speakerNotes": "Highlight the economic value. Detecting bearing spalling on Day 45 costs $200 for a planned bearing swap; waiting until Day 90 costs $100,000 when the motor seizes and tears through the assembly line."
        },
        {
            "title": "Operational Observability: Grafana 10 Dashboards",
            "bullets": [
                "Operational Views: Highlighting real-time anomalies with color-coded severity thresholds.",
                "Flux Query Language: Dynamic filtering, windowing, and anomaly scoring over InfluxDB buckets.",
                "Alerting Pipelines: Multi-channel notifications to PagerDuty, Slack, and automated webhooks.",
                "Downsampling: Continuous aggregation queries reducing historical data resolution for fast rendering."
            ],
            "codeOrDiagram": "Sample Flux Query in Grafana:\nfrom(bucket: \"iot_telemetry\")\n  |> range(start: -1h)\n  |> filter(fn: (r) => r._measurement == \"motor_telemetry\")\n  |> aggregateWindow(every: 1m, fn: mean, createEmpty: false)\n  |> yield(name: \"mean_temp\")",
            "speakerNotes": "Conclude Module 5. Emphasize that raw data is useless to an operator; Grafana dashboards must present clear, actionable insights with clear threshold alerts."
        }
    ],
    "lab": {
        "title": "Time-Series InfluxDB Line Protocol & TinyML Quantization",
        "overview": "Trainees ingest batch Line Protocol telemetry into InfluxDB v2, query time-series data using the InfluxDB UI, and analyze INT8 quantization calculations for embedded TinyML models.",
        "topology": """[ Synthetic Motor Telemetry ] ---> [ Line Protocol Ingestion ] ---> [ InfluxDB (Port 8086) ]\n                                                                           |\n                                                                           v\n                                                                 [ Grafana 10 Dashboard ]""",
        "virtualSteps": [
            "Open your terminal and navigate to the project directory: cd iot-teacher-companion",
            "Run the Capstone pipeline verification script: python3 labs/verify_capstone_pipeline.py",
            "Open your web browser and access InfluxDB v2 at http://localhost:8086 (iot_admin / iot_password123).",
            "In Data Explorer, select the 'iot_telemetry' bucket and execute a query on 'temperature_c' and 'vibration_rms'.",
            "Open Grafana at http://localhost:3000 (admin / admin) and verify real-time dashboard visualization."
        ],
        "physicalSteps": [
            "Wire an analog vibration piezo sensor (e.g., ADXL345 accelerometer via I2C) to an ESP32.",
            "Sample the sensor at 1,000 Hz into an internal ring buffer.",
            "Execute an on-chip 256-point Fast Fourier Transform (FFT) using the ESP-DSP library.",
            "Format the resulting spectral peak amplitudes into InfluxDB Line Protocol.",
            "Transmit the Line Protocol packet over Wi-Fi directly to the host machine InfluxDB port 8086."
        ],
        "verifyCommand": "python3 labs/verify_capstone_pipeline.py",
        "emergencyTable": [
            {
                "symptom": "InfluxDB returns HTTP 400 Bad Request with 'unable to parse line protocol'",
                "cause": "Line protocol formatting error: string tag without escape characters, or integer field missing the trailing 'i' character.",
                "diagnosis": "Inspect raw line protocol string sent in HTTP request body.",
                "quickFixCmd": "python3 -c \"print('Ensure integer fields end with i (e.g., count=42i) and strings are quoted')\""
            },
            {
                "symptom": "InfluxDB server RAM consumption shoots to 98% and crashes",
                "cause": "High cardinality explosion caused by writing unique timestamps or UUIDs into Line Protocol Tags instead of Fields.",
                "diagnosis": "Check InfluxDB series cardinality using 'influxdb series cardinality' command.",
                "quickFixCmd": "python3 -c \"print('Move high-entropy identifiers from Tags to Fields to prevent series key explosion')\""
            },
            {
                "symptom": "TinyML model running on microcontroller triggers HardFault exception",
                "cause": "Static tensor arena size was configured too small for the model's scratchpad buffer, corrupting the call stack.",
                "diagnosis": "Inspect TFLM error log for 'Arena size too small' message.",
                "quickFixCmd": "python3 -c \"print('Increase kTensorArenaSize by 20KB in firmware C++ definition')\""
            },
            {
                "symptom": "Grafana dashboard displays 'No data' for all time-series panels",
                "cause": "Time range filter in Grafana is set to 'Last 6 hours', but ingested synthetic test data was stamped with historical or future timestamps.",
                "diagnosis": "Change Grafana time picker to 'Last 15 minutes' or check system time synchronization.",
                "quickFixCmd": "python3 -c \"print('Omit client timestamp in Line Protocol write to let InfluxDB assign server now()')\""
            }
        ]
    },
    "exam": [
        {
            "q": "Why do Time-Series Databases (TSDB) like InfluxDB achieve 10x to 50x higher write throughput than traditional Relational Databases (PostgreSQL) when ingesting continuous IoT sensor streams?",
            "options": [
                "TSDBs do not use storage drives and keep all data permanently in GPU memory.",
                "TSDBs use Time-Structured Merge (TSM) trees with sequential append-only disk logging and columnar Delta-of-Delta / Gorilla compression, avoiding the random-access disk fragmentation and locking overhead of B-Tree indexes.",
                "TSDBs automatically delete 90% of incoming data without storing it.",
                "Relational databases cannot store floating-point numbers."
            ],
            "correctIndex": 1,
            "explanation": "Relational B-Tree indexes require costly disk seeks and row locks to update balanced tree nodes. InfluxDB uses an append-only LSM/TSM engine that writes data sequentially to disk and applies Gorilla compression, enabling hundreds of thousands of writes per second."
        },
        {
            "q": "What is the consequence of placing a high-entropy, continuously changing identifier (such as a unique random session UUID) into an InfluxDB Tag instead of a Field?",
            "options": [
                "The database will automatically convert the data into an MP3 audio file.",
                "It causes a High-Cardinality Explosion, where the database creates millions of individual series keys in memory, consuming all available server RAM and crashing the storage engine.",
                "It increases the internet connection speed of the server.",
                "It has zero impact on database performance."
            ],
            "correctIndex": 1,
            "explanation": "InfluxDB indexes all Tags in memory to accelerate queries. If a tag has millions of unique values (high cardinality), the series index grows exponentially in RAM, eventually exhausting memory and crashing the database."
        },
        {
            "q": "In stream processing architecture, what is the primary operational difference between a Tumbling Window and a Sliding Window?",
            "options": [
                "Tumbling windows run on microcontrollers, while sliding windows run on smartphones.",
                "Tumbling windows are fixed-length, contiguous, and non-overlapping (each event belongs to exactly one window), whereas Sliding windows overlap based on a defined slide interval (an event belongs to multiple overlapping windows).",
                "Tumbling windows can only process integers.",
                "Sliding windows do not use timestamps."
            ],
            "correctIndex": 1,
            "explanation": "A tumbling window moves in discrete, non-overlapping chunks (e.g. 10:00-10:05, 10:05-10:10). A sliding window advances incrementally (e.g. 5-minute average evaluated every 1 minute), causing windows to overlap."
        },
        {
            "q": "What is the primary technical and commercial benefit of applying INT8 post-training quantization to a neural network before deploying it onto an edge microcontroller via TinyML?",
            "options": [
                "It allows the microcontroller to connect to satellite networks.",
                "It reduces the model weight memory footprint by 75% (converting 32-bit floats to 8-bit integers) and accelerates inference using single-cycle integer arithmetic, allowing complex models to execute on microcontrollers with limited flash and RAM.",
                "It eliminates the need for sensor calibration.",
                "It converts machine learning models into HTML webpages."
            ],
            "correctIndex": 1,
            "explanation": "Quantization replaces 4-byte 32-bit floats with 1-byte 8-bit integers, shrinking model size by 75% so it fits in constrained microcontroller flash/RAM, while enabling fast hardware integer math with negligible loss in accuracy."
        }
    ]
}
