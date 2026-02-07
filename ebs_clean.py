import boto3

def fast_cleanup(ami_id, region='us-east-1'):
    ec2 = boto3.client('ec2', region_name=region)

    try:
        print(f"Deregistering {ami_id} and deleting associated snapshots...")
        # This one command handles the AMI and all its tied snapshots
        response = ec2.deregister_image(
            ImageId=ami_id,
            DeleteAssociatedSnapshots=True
        )
        print("Success! Response:", response.get('DeleteSnapshotResults'))
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    fast_cleanup('ami-088c9479422b5dfe8') # Replace with your ID