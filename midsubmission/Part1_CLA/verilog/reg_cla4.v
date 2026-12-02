module reg_cla4 (
    input            clk,
    input      [3:0] a,
    input      [3:0] b,
    input            cin,
    output reg [3:0] sum_q,
    output reg       cout_q
);
    reg  [3:0] a_q, b_q;
    reg        cin_q;
    wire [3:0] s;
    wire       co;

    cla4 u_cla (.a(a_q), .b(b_q), .cin(cin_q), .sum(s), .cout(co));

    always @(posedge clk) begin
        a_q    <= a;
        b_q    <= b;
        cin_q  <= cin;
        sum_q  <= s;
        cout_q <= co;
    end
endmodule
