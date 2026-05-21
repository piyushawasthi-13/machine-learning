#walent and  credits 

wallets 
class Wallet(model.Model):
    id = unique , pk 
    user_id (FK)
    currency (eg INR)
    status = (active , blocked)
    created_at = 
    updated_at 
    
class wallet_transcation:
    id = pk 
    wallet_id (FK)
    user_id 
    amount = 
    type= (credit / debit)
    balance_after_txn = (optional)
    reference_type = (order, refund , cashback)
    reference_id =order_id , refund_id etc
    status = pending , sucess , failed
    metaddata (json) = optional
    created_at = 
    
#to track where credits were used 
class credit_usages:
    id :(pk)
    credit_id (fk)
    transaction_id (fk)
    amount_used
    created_at
    