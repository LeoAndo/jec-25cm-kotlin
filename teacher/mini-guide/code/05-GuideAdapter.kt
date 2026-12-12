package jp.ac.jec.a05miniguide

import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.ImageView
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView
import com.google.android.material.dialog.MaterialAlertDialogBuilder

class GuideAdapter(private val entries: List<GuideEntry>) :
    RecyclerView.Adapter<GuideAdapter.ViewHolder>() {

    class ViewHolder(row: View) : RecyclerView.ViewHolder(row) {
        val imgEntry: ImageView = row.findViewById(R.id.img_entry)
        val txtName: TextView = row.findViewById(R.id.txt_name)
    }

    override fun getItemCount() = entries.size

    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ViewHolder {
        val row = LayoutInflater.from(parent.context).inflate(R.layout.list_item, parent, false)
        return ViewHolder(row)
    }

    override fun onBindViewHolder(holder: ViewHolder, position: Int) {
        val entry = entries[position]
        holder.imgEntry.setImageResource(entry.imageId)
        holder.txtName.text = entry.name
        holder.itemView.setOnClickListener { view ->
            MaterialAlertDialogBuilder(view.context)
                .setTitle(entry.name)
                .setMessage(entry.description)
                .setPositiveButton(R.string.close, null)
                .show()
        }
    }
}
