function prac4
x = 1:0.01:4;
y1 = -2*x.*sqrt(x-1);
hold off
hold on
grid on
axis equal
plot(x,y1,'linewidth',2,'color','b')
title('y(x)=-2x*sqrt(x-1)');
xlabel('x');
ylabel('y(x)');



% t = -1.29:0.01:1.29;
% x = tan(t).^2+1;
% hold off
% hold on
% grid on
% axis equal
% plot(t-2*pi,x,'linewidth',2,'color','b')
% plot(t-pi,x,'linewidth',2,'color','b')
% plot(t,x,'linewidth',2,'color','b')
% plot(t+pi,x,'linewidth',2,'color','b')
% plot(t+2*pi,x,'linewidth',2,'color','b')
% %legend('x=tan^2(t)+1','Location','SouthEast')
% title('x(t)=tan^2(t)+1');
% xlabel('t');
% ylabel('x(t)');
end
