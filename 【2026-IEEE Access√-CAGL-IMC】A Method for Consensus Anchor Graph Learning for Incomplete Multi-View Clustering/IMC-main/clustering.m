function [UU,VV,C,P,Z_final,iter,obj, Z, W] = clustering(X, Y, lambda1, lambda2, k, numanchor,ind)
% m      : the number of anchor. the size of Z is m*n.
% lambda : the hyper-parameter of regularization term.
% d      : the number of cluster.
% X      : di*n

%% initialize

maxIter = 50 ; % the number of iterations

m = numanchor;
numclass = length(unique(Y));
numview = length(X);
numsample = size(Y,1);

P = cell(numview, 1);           % di * k
C = zeros(k, m);                % d  * m
Z = cell(numview, 1);           % m  * n
W = cell(numview, 1);           % m  * m

Z_final = zeros(m, numsample);  % m  * n

missingindex = constructA(ind);

for i = 1:numview
    if size(X{i}, 2) ~= numsample
        X{i} = X{i}';
    end

    di = size(X{i}, 1);
    P{i} = zeros(di, k);    % di * k
    Z{i} = zeros(m, numsample); % m * n
    W{i} = eye(m);
end

Z_final(:,1:m) = eye(m);

alpha = ones(1,numview)/numview;

flag = 1;
iter = 0;
%% iteration
while flag
    iter = iter + 1;
    
    %% optimize P_i
    for iv = 1:numview
        N = X{iv} * Z{iv}' * C';
        [U, ~, V] = svd(N, 'econ');
        P{iv} = U * V';
    end

    %% optimize C
    M = 0;
    for iv = 1:numview
        M = M + alpha(iv)^2 * P{iv}' * X{iv} * Z{iv}';
    end
    [U,~,V] = svd(M, 'econ');
    C = U * V';

    %% optimize Z_i
    for iv = 1:numview
        coef = lambda1 / alpha(iv)^2;
        F = C' * P{iv}' * X{iv} + coef * W{iv}' * Z_final;
        for in = 1:numsample
            E = coef + ind(in, iv);
            ut = F(:, in) / E;
            Z{iv}(:, in) = EProjSimplex_new(ut');
        end
    end
    
    %% optimize Z_final
    F = 0;
    for iv = 1:numview
        F = F + lambda1 * Z{iv}' * W{iv}';
    end
    E = numview * lambda1 + lambda2;
    F = F';

    for in = 1:numsample
        ut = F(:, in)/E;
        Z_final(:, in) = EProjSimplex_new(ut);
    end

    %% optimize W
    for iv = 1:numview
        [U, ~, V] = svd(Z_final * Z{iv}', 'econ');
        W{iv} = U * V';
    end

    %% optimize alpha
    M = zeros(numview,1);
    for iv = 1:numview
        M(iv) = norm(X{iv} - P{iv} * C * (Z{iv}.*repmat(missingindex{iv},m,1)),'fro');
    end
    Mfra = M.^-1;
    Q = 1/sum(Mfra);
    alpha = Q*Mfra;

    %%
    term1 = 0;
    term2 = 0;
    for iv = 1:numview
        term1 = term1 + alpha(iv)^2 * norm(X{iv} - P{iv} * C * (Z{iv}.*repmat(missingindex{iv},m,1)),'fro')^2;
        term2 = term2 + lambda1 * norm(W{iv} * Z{iv} - Z_final, 'fro')^2;
    end
    term3 = lambda2 * norm(Z_final, 'fro')^2;
    obj(iter) = term1 + term2 + term3;
    
    if (iter > 5) && ((lambda1 < 10 && abs((obj(iter-1)-obj(iter)) * lambda1 * lambda2/(obj(iter-1)))>3e-4) || (lambda2>10 && abs((obj(iter-1)-obj(iter)) * lambda1 * lambda2/(obj(iter-1)))<3e-10) || iter == maxIter)
	    [UU,~,VV]=svd(Z_final','econ');
        UU = UU(:,1:numclass);
        flag = 0;
    end
end
