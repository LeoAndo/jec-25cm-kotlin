package jp.ac.jec.a05miniguide

import android.os.Bundle
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val recyclerView = findViewById<RecyclerView>(R.id.recycler_view)
        val entries = listOf(
            GuideEntry(R.drawable.entry_01, "あんぱん", "てっぺんの黒ごまが目印。半分に割ると、あんこが顔を出します。"),
            GuideEntry(R.drawable.entry_02, "メロンパン", "表面の格子模様を描きました。私はカリッとした端から食べるのが好きです。"),
            GuideEntry(R.drawable.entry_03, "クロワッサン", "三日月のような形のパン。何層にも重なった生地を線で描きました。")
        )
        recyclerView.layoutManager = LinearLayoutManager(this)
        recyclerView.adapter = GuideAdapter(entries)
    }
}
