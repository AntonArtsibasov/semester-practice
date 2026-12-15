clear;
clc;
hold on;
grid on;

for i = -4:0.2:4
    for j = -0.5:0.1:0.5
        x1_0 = i;
        x2_0 = j;
        sim('E:\Kurs2\Semester3\Practice_s3\Practice_semester3.slx');
        plot(x1,x2);
        drawnow;
    end
end


