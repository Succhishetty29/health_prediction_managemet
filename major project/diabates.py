import pickle

# def
def diabates(test_data):
    # test_data=[12,23,3,12,6,6,7,1]
    dt = 'dataset/models/Diabates/diabetes_decision_tree_model.sav'
    knn='dataset/models/Diabates/diabetes_knn_model.sav'
    lr='dataset/models/Diabates/diabetes_logistic_regression_model.sav'
    nb='dataset/models/Diabates/diabetes_naive_bayes_model.sav'
    rf='dataset/models/Diabates/diabetes_random_forest_model.sav'

    xclass=['not diabetic','diabetic']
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
    return ([
        [xclass[dtp[0]], round(max(dtm.predict_proba([test_data])[0])*100)],
        [xclass[knnp[0]], round(max(knnm.predict_proba([test_data])[0])*100)],
        [xclass[lrp[0]], round(max(lrm.predict_proba([test_data])[0])*100)],
        [xclass[nbp[0]], round(max(nbm.predict_proba([test_data])[0])*100)],
        [xclass[rfp[0]], round(max(rfm.predict_proba([test_data])[0])*100)]
    ])
# result=diabates([12,23,3,12,6,6,7,1])

