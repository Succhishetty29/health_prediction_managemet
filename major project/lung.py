import pickle

# def
def lung(test_data):
    print(test_data)
    # test_data=[12,23,3,12,6,6,7,1]
    dt = 'dataset/models/Lung Cancer/lung_cancer_decision_tree_model.sav'
    knn='dataset/models/Lung Cancer/lung_cancer_knn_model.sav'
    lr='dataset/models/Lung Cancer/lung_cancer_logistic_regression_model.sav'
    nb='dataset/models/Lung Cancer/lung_cancer_naive_bayes_model.sav'
    rf='dataset/models/Lung Cancer/lung_cancer_random_forest_model.sav'

    xclass=['no Lung Cancer',"Lung Cancer"]
    with open(dt, 'rb') as file:
        dtm = pickle.load(file)
    with open(knn, 'rb') as file:
        knnm = pickle.load(file)
    with open(lr, 'rb') as file:
        lrm = pickle.load(file)
    with open(nb, 'rb') as file:
        nbm = pickle.load(file)
    with open(rf, 'rb') as file:
        rfm = pickle.load(file)

    dtp = dtm.predict([test_data])
    knnp = knnm.predict([test_data])
    lrp = lrm.predict([test_data])
    nbp = nbm.predict([test_data])
    rfp = rfm.predict([test_data])

    print(f"Lung DTP[0]: {dtp[0]}, KNNP[0]: {knnp[0]}, LRP[0]: {lrp[0]}, NBP[0]: {nbp[0]}, RFP[0]: {rfp[0]}")
    print(f"Length of xclass (Lung): {len(xclass)}")

    return ([
        [xclass[dtp[0]], round(max(dtm.predict_proba([test_data])[0])*100)],
        [xclass[knnp[0]], round(max(knnm.predict_proba([test_data])[0])*100)],
        [xclass[lrp[0]], round(max(lrm.predict_proba([test_data])[0])*100)],
        [xclass[nbp[0]], round(max(nbm.predict_proba([test_data])[0])*100)],
        [xclass[rfp[0]], round(max(rfm.predict_proba([test_data])[0])*100)]
    ])
# result=diabates([12,23,3,12,6,6,7,1,1,21,1,1,1])

