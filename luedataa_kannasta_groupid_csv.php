
<?php

header("Content-Type: application/json; charset=UTF-8");

$servername = "localhost"; 
$username = "root";
$password = "";
$dbname = "measurements";

try {
    mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

    $groupid = isset($_GET['groupid']) ? (int)$_GET['groupid'] : 0;

    if ($groupid <= 0) {
        http_response_code(400);
        echo json_encode(["error" => "Invalid groupid"]);
        exit;
    }

    $conn = new mysqli(
        $servername,
        $username,
        $password,
        $dbname
    );

    $conn->set_charset("utf8mb4");

    $sql = "SELECT timestamp, groupid, from_mac, to_mac,
            sensorvalue_a, sensorvalue_b, sensorvalue_c,
            sensorvalue_d, sensorvalue_e, sensorvalue_f
            FROM rawdata
            WHERE groupid = ?
            ORDER BY id DESC
            LIMIT 20";

    $stmt = $conn->prepare($sql);
    $stmt->bind_param("i", $groupid);
    $stmt->execute();

    $result = $stmt->get_result();
    $data = $result->fetch_all(MYSQLI_ASSOC);

    echo json_encode($data, JSON_UNESCAPED_UNICODE);

    $stmt->close();
    $conn->close();

} catch (Throwable $e) {
    http_response_code(500);
    echo json_encode(["error" => "Database error"]);
}
?>
