clear all;

addpath('files');
addpath('measure');

datadir = '';

dataname = {'BDGP_4view'};

numname = {'_Per0.1'};

maxNumCompThreads('automatic');

for idata = 1 : length(dataname)
    for dataIndex = 1:length(numname)
        % tic
        ResBest = zeros(9, 8);
        ResStd = zeros(9, 8);
        % result = [Fscore Precision Recall nmi AR Entropy ACC Purity];

        file = [cell2mat(dataname(idata))];
        datafile = [datadir, file, cell2mat(numname(dataIndex)), '.mat'];
        disp(datafile)
        
        % data preperation
        try
            load(datafile);
        catch
            continue
        end
        
        gt = truelabel;
        cls_num = length(unique(gt));
        k = cls_num;

        [X1, ind] = findindex(data, index);

        %% initialization
        maxAcc = 0;

        TempLambda1 = [0.01, 0.1, 1, 10, 100];
        TempLambda2 = [1, 10, 100, 1000];
        numanchor = k;

        ACC = zeros(length(TempLambda1),length(TempLambda2));
        NMI = zeros(length(TempLambda1), length(TempLambda2));
        Purity = zeros(length(TempLambda1), length(TempLambda2));
        idx = 1;

        %% clustering
        for LambdaIndex1 = 1 : length(TempLambda1)
            lambda1 = TempLambda1(LambdaIndex1);
            for LambdaIndex2 = 1 : length(TempLambda2)
                % tic
                lambda2 = TempLambda2(LambdaIndex2);

                disp([char(dataname(idata)), char(numname(dataIndex)), '-l1=', num2str(lambda1), '-l2=', num2str(lambda2)]);

                para.c = cls_num; % K: number of clusters
                para.k = lambda1; % m: number of nearest anchors
                
                [F,V,C,P,Z_final,iter,obj,Z,R] = clustering(X1,gt,lambda1,lambda2,k,numanchor,ind); % X,Y,lambda,d,numanchor

                F = F ./ repmat(sqrt(sum(F .^ 2, 2)), 1, k);

                stream = RandStream.getGlobalStream;
                reset(stream);
                
                % MAXiter 수 제한
                MAXiter = 1000; % Maximum number of iterations for KMeans
                REPlic = 20;    % Number of replications for KMeans

                for rep = 1 : 20
                    pY = kmeans(F, cls_num, 'maxiter', MAXiter, 'replicates', REPlic, 'emptyaction', 'singleton');
                    res(rep, : ) = Clustering8Measure(gt, pY);
                end

                idx = idx + 1;

                %% result
                tempResBest(dataIndex, : ) = mean(res);
                tempResStd(dataIndex, : ) = std(res);

                ACC(LambdaIndex1, LambdaIndex2) = tempResBest(dataIndex, 7);
                NMI(LambdaIndex1, LambdaIndex2) = tempResBest(dataIndex, 4);
                Purity(LambdaIndex1, LambdaIndex2) = tempResBest(dataIndex, 8);
                
                for tempIndex = 1 : 8
                    if tempResBest(dataIndex, tempIndex) > ResBest(dataIndex, tempIndex)
                        if tempIndex == 7
                            newZ = Z_final;
                            newF = F;
                        end
                        ResBest(dataIndex, tempIndex) = tempResBest(dataIndex, tempIndex);
                        ResStd(dataIndex, tempIndex) = tempResStd(dataIndex, tempIndex);
                    end
                end
                
            end
        end
        time1 = toc;
        disp(time1);

        disp(ACC)
        disp(NMI)
        disp(Purity)
        PResBest = ResBest(dataIndex, :);
        
        disp([num2str(PResBest(7)), ' / ', num2str(PResBest(4)), ' / ', num2str(PResBest(8))])
        save(['result/', file, '_result.mat'], 'ACC', 'NMI', 'Purity');
    end
end
