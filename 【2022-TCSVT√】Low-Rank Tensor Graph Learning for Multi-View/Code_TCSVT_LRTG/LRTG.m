function [Z,Y,S] = FGMSC(X,k,opts)
% k is the number of nearest neighbor
lambda2   = opts.lambda;
tol       = opts.tol;
rank      = opts.Rank;
rho       = opts.rho;
% disp([lambda2,rho])
 
v      = length(X);
num   = size(X{1},2);

%% =====================  Initialization =====================

%initialize weighted_distX
SUM = zeros(num);
for i = 1:v
    distX_initial(:,:,i) =  L2_distance_1(X{i},X{i}) ;                  %initialize X
    SUM                  =  SUM + distX_initial(:,:,i);
end
distX         = 1/v*SUM;
[distXs, idx] = sort(distX,2);
% 
S    = zeros(num);
rr   = zeros(num,1);
for i = 1:num
    di      = distXs(i,2:k+2);
    rr(i)   = 0.5*(k*di(k+1) - sum(di(1:k)));
    id      = idx(i,2:k+2);
    S(i,id) = (di(k+1)-di)/(k*di(k+1)-sum(di(1:k))+eps);               %initialize S
end;

S = (S+S')/2;                                                         % initialize F
D = diag(sum(S));
L = D - S;
Phi           = zeros(num,num,v);
Y             = Phi;
max_rho       = 1e10;
beta_rho      = 1.5;
for i = 1:v
    Theta{i} = zeros(size(X{i}));   
    XTX{i}   = X{i}'*X{i};
    E{i}     = zeros(size(X{i},1),num);  
    Xnorm(i) = norm(X{i},'fro');
end
XXnorm       = sum(Xnorm); 
for iter = 1:100
   %% 1) Update Z
    temp          = Y - Phi/rho;
    Z             = tucker_hooi(temp,rank);
%     [vecz, ~]  = wshrinkObj(temp(:),1/rho,sX,0,3);    
%     Z             =  reshape(vecz, sX);
    
    %% 2) Update E
    F  = [];
    for i = 1:v
        F = [F;X{i} - X{i}*Y(:,:,i) + Theta{i}/rho];
    end
    [Econcat] = solve_l1l2(F,1/rho);
    
    beg_ind = 0;
    end_ind = 0;
    for i=1:v
        if(i>1)
            beg_ind = beg_ind + size(X{i-1},1);
        else
            beg_ind = 1;
        end
        end_ind = end_ind + size(X{i},1);
        E{i}    = Econcat(beg_ind:end_ind,:);
    end
    
     %% 4) Update Y
    for i = 1:v
       tempA    = rho*eye(num,num) + rho* XTX{i};
       tempB    = lambda2*(L + L');
       tempC    = rho*X{i}'*(X{i} - E{i} + Theta{i}/rho) + rho*Z(:,:,i) + Phi(:,:,i);
       Y(:,:,i) = (tempA + tempB)\tempC;
    end
    
    %% 3) Update S
     % update weighted_distX
    SUM = zeros(num,num);
    for i = 1 : v
        distX_updated(:,:,i) = L2_distance_1(Y(:,:,i),Y(:,:,i));
%         omega(1,i)           = (0.5*p) / (sqrt(sum(sum( distX_updated(:,:,i).*S)))^(2-p));               % update X
%         distX_updated(:,:,i) = omega(i)*distX_updated(:,:,i) ;
%         SUM                  = SUM + omega(i)*distX_updated(:,:,i);
        SUM                  = SUM + distX_updated(:,:,i);
    end
 
    distX         = SUM;
    [distX1, idx] = sort(distX,2);
    [lambda3]     = cal_gamma(num,distX1,lambda2,k); 
    S             = updateS(num,distX1,idx,k);
    S  = (S+S')/2;                                                     
    D  = diag(sum(S));
    L  = D - S;
    

    clear err
    err    = 0;
    for i = 1:v
       Error{i}     = X{i} - X{i}*Y(:,:,i) - E{i};
       ErrorNorm(i) = norm(Error{i},'fro');
       chag1        = norm(Error{i},inf);
       Theta{i}     = Theta{i} + rho*Error{i};
       err          = max(err,chag1);       
    end
     error(iter) = sum(ErrorNorm)/XXnorm;
     Phi         = Phi + rho*(Z - Y);
     chag2       = max(abs(Z(:) - Y(:)));

    if error(iter) < tol && max(err,chag2) < tol
       iter
       break
    end
 
    rho = min(rho*beta_rho,max_rho);
    fprintf('FGMSC: iter = %d   err1 = %f  err2 = %f  err3 = %f \n\n', iter, error(iter),err, chag2);
    error2(iter) = err;
    error3(iter) = chag2;
    
end
% out.err1 = error;
% out.err2 = error2;
% out.err3 = error3;