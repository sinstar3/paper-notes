function [A] = updateS(num, distX,idx,k)

% num = size(X,2);
A   = zeros(num);
for i=1:num
    di    = distX(i,2:k+2);
    sumk  = 0;
    for j = 1:k
        sumk  = sumk+di(j);
    end
    for j = 1:k
        A(i,idx(i,j+1)) = (di(k+1)-di(j))/(k*di(k+1)-sumk);
    end
end

 